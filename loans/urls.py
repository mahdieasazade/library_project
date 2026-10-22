from django.urls import path
from . import views

urlpatterns = [
    path("request/<int:book_id>/", views.request_loan, name="request_loan"),
    path('my-loans/',views.my_loans,name="my_loans"),
    path("return/<int:loan_id>/",views.return_loan,name="return_loan")
]