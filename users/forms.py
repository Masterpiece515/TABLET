from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.utils.translation import gettext_lazy as _
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        help_text='Ваш пароль не должен быть слишком похож на другую вашу личную информацию. Пароль должен содержать минимум 8 символов. Пароль не должен быть часто используемым. Пароль не должен состоять только из цифр.'
    )
    password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput,
        help_text='Введите тот же пароль, что и выше, для подтверждения.'
    )

    first_name = forms.CharField(
        label='Имя',
        max_length=150,
        required=True,
        help_text='Введите ваше имя'
    )
    last_name = forms.CharField(
        label='Фамилия',
        max_length=150,
        required=True,
        help_text='Введите вашу фамилию'
    )

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'role')
        labels = {
            'username': 'Имя пользователя',
            'email': 'Email адрес',
            'role': 'Роль',
        }
        help_texts = {
            'username': 'Обязательное поле. Не более 150 символов. Только буквы, цифры и символы @/./+/-/_',
        }


from django.utils.translation import gettext_lazy as _
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        help_text='Ваш пароль не должен быть слишком похож на другую вашу личную информацию. Пароль должен содержать минимум 8 символов. Пароль не должен быть часто используемым. Пароль не должен состоять только из цифр.'
    )
    password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput,
        help_text='Введите тот же пароль, что и выше, для подтверждения.'
    )

    first_name = forms.CharField(
        label='Имя',
        max_length=150,
        required=True,
        help_text='Введите ваше имя'
    )
    last_name = forms.CharField(
        label='Фамилия',
        max_length=150,
        required=True,
        help_text='Введите вашу фамилию'
    )

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'role')
        labels = {
            'username': 'Имя пользователя',
            'email': 'Email адрес',
            'role': 'Роль',
        }
        help_texts = {
            'username': 'Обязательное поле. Не более 150 символов. Только буквы, цифры и символы @/./+/-/_',
        }


from django.utils.translation import gettext_lazy as _
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        help_text='Ваш пароль не должен быть слишком похож на другую вашу личную информацию. Пароль должен содержать минимум 8 символов. Пароль не должен быть часто используемым. Пароль не должен состоять только из цифр.'
    )
    password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput,
        help_text='Введите тот же пароль, что и выше, для подтверждения.'
    )

    first_name = forms.CharField(
        label='Имя',
        max_length=150,
        required=True,
        help_text='Введите ваше имя'
    )
    last_name = forms.CharField(
        label='Фамилия',
        max_length=150,
        required=True,
        help_text='Введите вашу фамилию'
    )

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'role')
        labels = {
            'username': 'Имя пользователя',
            'email': 'Email адрес',
            'role': 'Роль',
        }
        help_texts = {
            'username': 'Обязательное поле. Не более 150 символов. Только буквы, цифры и символы @/./+/-/_',
        }


from django.utils.translation import gettext_lazy as _
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        help_text='Ваш пароль не должен быть слишком похож на другую вашу личную информацию. Пароль должен содержать минимум 8 символов. Пароль не должен быть часто используемым. Пароль не должен состоять только из цифр.'
    )
    password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput,
        help_text='Введите тот же пароль, что и выше, для подтверждения.'
    )

    first_name = forms.CharField(
        label='Имя',
        max_length=150,
        required=True,
        help_text='Введите ваше имя'
    )
    last_name = forms.CharField(
        label='Фамилия',
        max_length=150,
        required=True,
        help_text='Введите вашу фамилию'
    )

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'role')
        labels = {
            'username': 'Имя пользователя',
            'email': 'Email адрес',
            'role': 'Роль',
        }
        help_texts = {
            'username': 'Обязательное поле. Не более 150 символов. Только буквы, цифры и символы @/./+/-/_',
        }



