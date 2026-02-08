from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Post


class postForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = '__all__'



class RegistrationForm(UserCreationForm):
    username = forms.CharField(max_length=255)
    first_name = forms.CharField(max_length=200 )
    last_name = forms.CharField(max_length=200)
    email = forms.EmailField()
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'first_name','last_name', 'email', 'password1', 'password2']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix=''