from django import forms
from .models import Ticket
from captcha.fields import CaptchaField


class TicketForm(forms.ModelForm):
    captcha = CaptchaField(
        label="کد امنیتی",
        error_messages={
            "invalid": "کد امنیتی واردشده صحیح نیست."
        }
    )

    class Meta:
        model = Ticket
        fields = [
            "full_name",
            "phone_number",
            "message_type",
            "message",
        ]