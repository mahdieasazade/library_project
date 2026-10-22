import jdatetime
from django import template

register = template.Library()

@register.filter
def jalali_date(value):
    if not value:
        return "-"

    if hasattr(value, "hour"):
        return jdatetime.datetime.fromgregorian(
            datetime=value
        ).strftime("%Y/%m/%d %H:%M")

    return jdatetime.date.fromgregorian(
        date=value
    ).strftime("%Y/%m/%d")