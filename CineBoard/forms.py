from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import Film, Comment, VipBooking

class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = '__all__'

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ('email',)

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']

class VipBookingForm(forms.ModelForm):
    class Meta:
        model = VipBooking
        fields = ['film', 'seat_number']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if VipBooking.objects.filter(user=self.user).exists():
            raise ValidationError("Вы уже забронировали VIP место! Один человек может взять только 1 место.")
        return cleaned_data