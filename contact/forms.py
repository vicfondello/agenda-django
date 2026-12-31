from typing import Any

from django import forms
from django.contrib.auth import password_validation
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from contact.models import Contact


class ContactForm(forms.ModelForm):
    picture = forms.ImageField(
        widget=forms.FileInput(attrs={"accept": "image/*"}), required=False
    )

    class Meta:
        model = Contact
        fields = (
            "first_name",
            "last_name",
            "phone",
            "email",
            "description",
            "category",
            "picture",
        )

    def clean(self) -> dict[str, Any]:
        cleaned_data = self.cleaned_data
        first_name = cleaned_data.get("first_name")
        last_name = cleaned_data.get("last_name")

        if first_name == last_name:
            self.add_error(
                "last_name",
                ValidationError(
                    "Nome e sobrenome não podem ser iguais", code="invalid"
                ),
            )

        return super().clean()

    def clean_first_name(self):
        first_name = self.cleaned_data.get("first_name")

        if first_name == "ABC":
            self.add_error(
                "first_name", ValidationError("Mensagem de erro 01", code="invalid")
            )

        return first_name


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(required=True, min_length=3)
    last_name = forms.CharField(required=True, min_length=3)
    email = forms.EmailField()

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "email",
            "username",
            "password1",
            "password2",
        )

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email=email).exists():
            self.add_error(
                "email",
                ValidationError("E-mail já vinculado a uma conta.", code="invalid"),
            )

        return email


class RegisterUpdateForm(forms.ModelForm):
    first_name = forms.CharField(
        min_length=2,
        max_length=30,
        required=True,
        help_text="Required",
        error_messages={"min_length": "Please, add more 2 letters."},
    )

    last_name = forms.CharField(
        min_length=2,
        max_length=30,
        required=True,
        help_text="Required",
        error_messages={"min_length": "Please, add more 2 letters."},
    )

    password1 = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text=password_validation.password_validators_help_text_html(),
        required=False,
    )

    password2 = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text="Use the same password as before",
        required=False,
    )

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "email",
            "username",
        )

    def save(self, commit=True):
        cleaned_data = self.cleaned_data
        user = super().save(commit=False)

        password = cleaned_data.get("password1")

        if password:
            user.set_password(password)

        if commit:
            user.save()

        return user

    def clean(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")

        # Só valida igualdade se ao menos uma senha foi digitada,
        # evita erro de "senhas não batem" quando os dois campos vêm vazios
        if (password1 or password2) and password1 != password2:
            self.add_error("password2", ValidationError("Senhas não batem."))

        return super().clean()

    def clean_email(self):
        email = self.cleaned_data.get("email")
        current_email = self.instance.email

        # Só bloqueia se o e-mail mudou: permite salvar o form
        # sem acusar "já em uso" contra o próprio e-mail do usuário
        if current_email != email and User.objects.filter(email=email).exists():
            self.add_error(
                "email",
                ValidationError("E-mail já vinculado a uma conta.", code="invalid"),
            )
        return email

    def clean_password1(self):
        password1 = self.cleaned_data.get("password1")

        if password1:
            # Reaproveita os validadores padrão do Django (tamanho, senha comum, etc.)
            try:
                password_validation.validate_password(password1)
            except ValidationError as errors:
                self.add_error("password1", ValidationError(errors))

        return password1
