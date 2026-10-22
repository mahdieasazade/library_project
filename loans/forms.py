from django import forms
from .models import Loan
import jdatetime


class LoanForms(forms.ModelForm):
    due_date = forms.CharField(
        label="مهلت بازگشت",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "تاریخ بازگشت را انتخاب کنید",
            "readonly": "readonly",
            "autocomplete": "off",
        })
    )

    class Meta:
        model = Loan
        fields = ["due_date"]

    def clean_due_date(self):
        value = self.cleaned_data["due_date"]

        try:
            year, month, day = map(int, value.split("/"))
            return jdatetime.date(year, month, day).togregorian()
        except (ValueError, TypeError):
            raise forms.ValidationError(
                "لطفاً تاریخ معتبر را از تقویم انتخاب کنید."
            )
