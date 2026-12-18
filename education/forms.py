from django import forms
from .models import Enrollment
from django.forms import formset_factory


class GradeEntryForm(forms.Form):
    enrollment = forms.ModelChoiceField(
        queryset=Enrollment.objects.none(),
        widget=forms.HiddenInput(),
    )

    formative_score = forms.DecimalField(
        label="نمره تکوینی",
        max_digits=5,
        decimal_places=2,
        required=False,
        min_value=0,
        max_value=20,
        widget=forms.NumberInput(attrs={
            "step": "0.25",
            "min": "0",
            "max": "20",
            "class": "form-control",
            "placeholder": "تکوینی",
        }),
    )

    final_score = forms.DecimalField(
        label="نمره پایانی",
        max_digits=5,
        decimal_places=2,
        required=False,
        min_value=0,
        max_value=20,
        widget=forms.NumberInput(attrs={
            "step": "0.25",
            "min": "0",
            "max": "20",
            "class": "form-control",
            "placeholder": "پایانی",
        }),
    )

    def __init__(self, *args, enrollment_queryset=None, **kwargs):
        super().__init__(*args, **kwargs)

        if enrollment_queryset is not None:
            self.fields["enrollment"].queryset = enrollment_queryset

GradeEntryFormSet = formset_factory(
    GradeEntryForm,
    extra=0,
    max_num=200,
    validate_max=True,
)
