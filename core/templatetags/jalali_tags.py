import jdatetime
from django import template

register = template.Library()


@register.filter(name="to_jalali")
def to_jalali(value):
    if not value:
        return ""

    try:
        jalali_date = jdatetime.date.fromgregorian(
            date=value
        )

        months = [
            "فروردین",
            "اردیبهشت",
            "خرداد",
            "تیر",
            "مرداد",
            "شهریور",
            "مهر",
            "آبان",
            "آذر",
            "دی",
            "بهمن",
            "اسفند",
        ]

        return (
            f"{jalali_date.day} {months[jalali_date.month - 1]} {jalali_date.year}"
        )

    except (ValueError, TypeError):
        return ""