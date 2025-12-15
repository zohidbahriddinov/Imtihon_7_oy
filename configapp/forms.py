from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.forms import DateInput
from django.shortcuts import render
from django.http import HttpResponse
from django import forms
from .models import ContactMessage
from django import forms
from django.utils import timezone
from captcha.fields import ReCaptchaField
from captcha.widgets import ReCaptchaV2Checkbox
from rest_framework.exceptions import ValidationError
import re


class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='login', widget=forms.TextInput(attrs={'class': 'form-control  '}))
    password = forms.CharField(label='password', widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'password',)

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'name-field',
                'placeholder': 'Ismingiz'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'id': 'email-field',
                'placeholder': 'Email manzilingiz'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'subject-field',
                'placeholder': 'Mavzu'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'id': 'message-field',
                'rows': 10,
                'placeholder': 'Xabaringiz'
            }),
        }


class HomeAboutForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'full_name', 'title', 'short_bio', 'detailed_bio',
            'profile_image', 'birth_date', 'website', 'phone',
            'city', 'email', 'degree', 'age', 'freelance_available',
            'resume_file', 'linkedin', 'github', 'leetcode', 'gmail',
            'hero_background', 'hero_title', 'hero_subtitles', 'is_active'
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Toʻliq ism'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masalan: Backend Developer'}),
            'short_bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Qisqacha maʼlumot'}),
            'detailed_bio': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Batafsil maʼlumot'}),
            'birth_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'website': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998 00 000 00 00'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Toshkent shahri'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'degree': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masalan: Bachelor'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'linkedin': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'LinkedIn havola'}),
            'github': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'GitHub havola'}),
            'leetcode': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'LeetCode havola'}),
            'gmail': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Gmail manzil'}),
            'hero_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Hero sarlavha'}),
            'hero_subtitles': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Developer, Designer, Freelancer'}),
        }


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'percentage', 'category', 'order']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masalan: Python, Django, JavaScript'
            }),
            'percentage': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 100,
                'step': 5
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
        }
        labels = {
            'name': 'Skill nomi',
            'percentage': 'Foiz (%)',
            'category': 'Kategoriya',
            'order': 'Tartib raqami'
        }
        help_texts = {
            'percentage': '0 dan 100 gacha bo\'lishi kerak',
            'order': 'Kichik raqamlar birinchi ko\'rinadi'
        }

    def clean_percentage(self):
        """Percentage ni 0-100 oralig'ida tekshirish"""
        percentage = self.cleaned_data['percentage']
        if percentage < 0 or percentage > 100:
            raise forms.ValidationError("Foiz 0 dan 100 gacha bo'lishi kerak!")
        return percentage


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_type': forms.Select(attrs={'class': 'form-control'}),
            'current': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        current = cleaned_data.get('current')
        end_date = cleaned_data.get('end_date')

        if current and end_date:
            raise forms.ValidationError("Agar 'Hozirgi ish' belgilangan bo'lsa, tugash sanasini bo'sh qoldiring")

        if not current and not end_date:
            raise forms.ValidationError("Tugash sanasini kiriting yoki 'Hozirgi ish'ni belgilang")

        return cleaned_data


class CategoryForm(forms.ModelForm):
    class Meta:
        model = PortfolioCategory
        fields = ['name', 'filter_name', 'order']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'filter_name': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class PortfolioForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = '__all__'
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'short_description': forms.TextInput(attrs={'class': 'form-control'}),
            'detailed_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'github_link': forms.URLInput(attrs={'class': 'form-control'}),
            'live_demo_link': forms.URLInput(attrs={'class': 'form-control'}),
            'technologies_used': forms.TextInput(attrs={'class': 'form-control'}),
        }

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = '__all__'
        widgets = {
            'icon_class': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'bi bi-briefcase yoki fas fa-cog'
            }),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Xizmat haqida batafsil tavsif'
            }),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ContactInfoForm_1(forms.ModelForm):
    delete_phone = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput(attrs={'id': 'delete_phone_field'}),
        label="Telefonni o'chirish"
    )

    class Meta:
        model = ContactInfo
        fields = '__all__'
        widgets = {
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Manzil'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+998 90 123 45 67 (Ixtiyoriy)',
                'maxlength': 20,
                'autocomplete': 'off',
                'id': 'phone_field'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@email.com'
            }),
            'map_embed_code': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Google Maps embed kodi'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch'
            }),
        }
        labels = {
            'map_embed_code': 'Google Maps Embed Kodi',
            'phone': 'Telefon raqami (Ixtiyoriy)'
        }
        help_texts = {
            'phone': 'Telefon raqamini o\'chirish uchun "Telefonni o\'chirish" tugmasini bosing',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone'].required = False
        self.fields['phone'].widget.attrs['class'] = 'form-control phone-input'

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')

        if not phone or phone.strip() == '':
            return ''

        cleaned = re.sub(r'[^\d+]', '', phone)

        if not cleaned:
            return ''

        if cleaned.startswith('998'):
            cleaned = '+' + cleaned
        elif cleaned.startswith('+998'):
            pass
        elif len(cleaned) == 9 and cleaned.isdigit():
            cleaned = '+998' + cleaned
        else:
            return phone

        if len(cleaned.replace('+', '')) < 9:
            raise ValidationError("Telefon raqami juda qisqa")

        return phone