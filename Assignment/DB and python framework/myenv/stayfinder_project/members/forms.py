from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile


class SignupForm(UserCreationForm):

    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=[('Owner', 'Owner'), ('Tenant', 'Tenant')])

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField()



class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'phone', 'photo']

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if not photo:
            return self.instance.photo

        extension = photo.name.rsplit('.', 1)[-1].lower() if '.' in photo.name else ''
        if extension not in {'jpg', 'jpeg', 'png'}:
            raise forms.ValidationError('Upload a JPG, JPEG, or PNG image.')
        if photo.size > 1_048_576:
            raise forms.ValidationError('The photo must be no larger than 1 MB.')
        if photo.content_type not in {'image/jpeg', 'image/png'}:
            raise forms.ValidationError('The uploaded file content must be JPEG or PNG.')
        return photo
class OTPForm(forms.Form):
    otp = forms.CharField(
        max_length=6,
        min_length=6
    )
