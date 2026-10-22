from django.db import models

class Book(models.Model):
    name = models.CharField(max_length=55)
    author = models.CharField(max_length=55)
    total_copies = models.IntegerField()

    def borrowed_copies(self):
        return self.loan_set.filter(returned_at__isnull=True).count()

    def available_book(self):
        return self.total_copies - self.borrowed_copies()


    class Meta:
        verbose_name = "کتاب"
        verbose_name_plural = "کتاب‌ها"

    def __str__(self):
        return self.name
    