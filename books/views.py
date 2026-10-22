from django.shortcuts import render,get_object_or_404
from .models import Book
from django.db.models import Q
from loans.models import Loan

def home(request):
    q = request.GET.get("q","")
    books = Book.objects.all()

    if q:
        books = books.filter(
            Q(name__icontains=q) | Q(author__icontains=q)
        )

    if request.user.is_authenticated:
        loans = Loan.objects.filter(
        user=request.user,
        returned_at__isnull=True
        ).select_related("book")
    else:
        loans = []

    return render(request, "books/index.html",{
        "books":books,
        "q":q,
        "loans":loans
    })


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "books/detail.html", {"book": book})