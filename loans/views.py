from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from books.models import Book
from .forms import LoanForms
from .models import Loan
from django.shortcuts import render
import jdatetime

@login_required
def request_loan(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    active_loan = Loan.objects.filter(
    book=book,
    user=request.user,
    returned_at__isnull=True
    ).exists()

    if active_loan:
        messages.error(request, "این کتاب را قبلا امانت گرفته اید.")
        return redirect("book_detail", pk=book.pk)

    if request.method == "POST":
        form = LoanForms(request.POST)

        if form.is_valid():
            if book.available_book() <= 0:
                messages.error(request, "این کتاب موجود نیست.")
                return redirect("book_detail", pk=book.pk)

            loan = form.save(commit=False)
            loan.book = book
            loan.user = request.user
            loan.save()

            messages.success(request, "درخواست امانت با موفقیت ثبت شد.")
            return redirect("book_detail", pk=book.pk)

    else:
        form = LoanForms(initial={
            "due_date": timezone.localdate() + timezone.timedelta(days=14)
        })

    return render(request, "loans/request_loan.html", {
        "form": form,
        "book": book,
    })


@login_required
def my_loans(request):
    loans = Loan.objects.filter(
    user=request.user
    ).select_related("book").order_by("-borrowed_at")

    return render(request, "loans/my_loans.html", {
    "loans": loans,
    })

@login_required
def return_loan(request, loan_id):
    loan = get_object_or_404(Loan,pk=loan_id,user=request.user,returned_at__isnull=True)

    if request.method == 'POST':
        loan.returned_at = timezone.now()
        loan.save(update_fields=["returned_at"])
        messages.success(request,"کتاب با موفقیت برگشت داده شد.")

    return redirect("my_loans")

