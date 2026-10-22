from django.db import models
from django.contrib.auth.models import User
from books.models import Book
from django.utils import timezone


class Loan(models.Model):
    book = models.ForeignKey(Book,on_delete=models.PROTECT,verbose_name="کتاب")
    user = models.ForeignKey(User,on_delete=models.PROTECT,verbose_name="کاربر")
    borrowed_at = models.DateTimeField(auto_now_add=True,verbose_name="زمان امانت")
    returned_at = models.DateTimeField(blank=True,null=True,verbose_name="زمان بازگشت")
    due_date = models.DateField(verbose_name="مهلت بازگشت")

    @property
    def status(self):
        if self.returned_at:
            return "برگشت داده شده"

        today = timezone.localdate()
        if self.due_date < today:
            return "دیر کرد"
        return "امانت فعال"

    class Meta:
        verbose_name = 'امانت'
        verbose_name_plural = 'امانات'

    def __str__(self):
        return f"{self.book.name} - {self.user.username}"

    