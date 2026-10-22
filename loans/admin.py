from django.contrib import admin,messages
from .models import Loan
import jdatetime
from .forms import LoanForms

@admin.register(Loan)
class Loan_Admin(admin.ModelAdmin):
    list_display = (
        'book',
        'user',
        'jalali_borrowed_at',
        'jalali_returned_at',
        'jalali_due_date',
        'loan_status',
    )

    list_filter = ('book', 'returned_at', 'due_date')
    ordering = ('-borrowed_at',)

    form = LoanForms

    @admin.display(description="وضعیت امانت")
    def loan_status(self, obj):
        return obj.status
    
    @admin.display(description="زمان امانت")
    def jalali_borrowed_at(self, obj):
        if obj.borrowed_at:
            return jdatetime.datetime.fromgregorian(
                datetime=obj.borrowed_at
            ).strftime('%Y/%m/%d %H:%M')

        return '-'

    @admin.display(description="زمان بازگشت")
    def jalali_returned_at(self, obj):
        if obj.returned_at:
            return jdatetime.datetime.fromgregorian(datetime=obj.returned_at).strftime('%Y/%m/%d %H:%M')

        return 'هنوز بازنگشته'

    @admin.display(description="مهلت بازگشت")
    def jalali_due_date(self, obj):
        if obj.due_date:
            return jdatetime.date.fromgregorian(
                date=obj.due_date
            ).strftime('%Y/%m/%d')

        return '-'
       
    actions = ['return_books']

    @admin.action(description="بازگشت کتاب‌های انتخاب‌شده")
    def return_books(self, request, queryset):
        from django.utils import timezone

        updated = queryset.filter(
            returned_at__isnull=True
        ).update(returned_at=timezone.now())

        if updated:
            self.message_user(
                request,
                f"{updated} امانت با موفقیت برگشت داده شد.",
                level=messages.SUCCESS
            )
        else:
            self.message_user(
                request,
                "تمام امانت‌های انتخاب‌شده قبلاً برگشت داده شده‌اند.",
                level=messages.WARNING
            )
            


# from django.contrib import admin
# from .models import Loan

# @admin.register(Loan)
# class Loan_Admin(admin.ModelAdmin):
#     list_display = ('book','user','borrowed_at','returned_at','due_date')

