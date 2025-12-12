from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile

class UserRegistrationForm(UserCreationForm):
    """用户注册表单"""
    email = forms.EmailField(required=True, label='邮箱')
    phone = forms.CharField(max_length=15, required=False, label='手机号')
    first_name = forms.CharField(max_length=30, required=True, label='姓氏')
    last_name = forms.CharField(max_length=30, required=True, label='名字')

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone', 'password1', 'password2')

class UserLoginForm(forms.Form):
    """用户登录表单"""
    username = forms.CharField(max_length=150, label='用户名')
    password = forms.CharField(widget=forms.PasswordInput, label='密码')

class UserProfileForm(forms.ModelForm):
    """用户资料表单"""
    class Meta:
        model = UserProfile
        fields = ('phone', 'avatar', 'birth_date', 'gender')
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
            'gender': forms.Select(choices=UserProfile._meta.get_field('gender').choices),
        }