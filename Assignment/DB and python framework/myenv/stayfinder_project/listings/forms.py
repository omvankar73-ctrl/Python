from django import forms
import re
import datetime

from listings.models import PG,Locality


class VisitRequestForm(forms.Form):

    visitor_name = forms.CharField(max_length=50)
    email = forms.EmailField(required=True)
    phone = forms.CharField(
        max_length=10,
        min_length=10
    )

    visit_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    people_count = forms.IntegerField(
        min_value=1,
        max_value=4
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if not re.fullmatch(r'[6-9][0-9]{9}', phone):
            raise forms.ValidationError(
                "Enter a valid 10-digit phone number starting with 6, 7, 8 or 9."
            )

        return phone

    def clean_visit_date(self):
        visit_date = self.cleaned_data['visit_date']

        if visit_date < datetime.date.today():
            raise forms.ValidationError("Visit date cannot be in the past.")

        return visit_date
class PGForm(forms.ModelForm):

    class Meta:
        model = PG

        fields = [
            'name',
            'locality',
            'monthly_rent',
            'gender_type',
            'available_beds',
            'photo',
        ]

        labels = {
            'name': 'PG Name',
            'locality': 'Select Locality',
            'monthly_rent': 'Monthly Rent',
            'gender_type': 'Gender Type',
            'available_beds': 'Available Beds',
        }

        help_texts = {
            'monthly_rent': 'Rent per bed in ₹',
        }

        widgets = {
            'monthly_rent': forms.NumberInput(attrs={
                'min': 1500,
                'max': 40000
            })
        }

    def clean_monthly_rent(self):
        rent = self.cleaned_data['monthly_rent']

        if rent < 1500 or rent > 40000:
            raise forms.ValidationError(
                'Rent must be between ₹1,500 and ₹40,000.'
            )

        return rent


class LocalityForm(forms.ModelForm):

    class Meta:
        model = Locality
        fields = ['name', 'city']

        labels = {
            'name': 'Locality Name',
            'city': 'City Name',
        }
