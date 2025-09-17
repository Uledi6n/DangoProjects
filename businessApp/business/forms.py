from django import forms
from .models import BusinessMan, Products


class BusinessManForm(forms.ModelForm):
    class Meta:
        model = BusinessMan
        fields = ["name", "email", "phone", "password","address", "profile"]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter full name",
                    "required": True,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter valid email",
                    "required": True,
                }
            ),
            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter phone number",
                    "required": True,
                }
            ),
            "password":forms.PasswordInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Enter password",
                    "required":True
                }
            ),
            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter location address",
                    "required": True,
                    "rows": 2,
                }
            ),
            "profile": forms.FileInput(
                attrs={
                    "class": "form-control",
                    "required": True,
                }
            ),
        }


class ProductsForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = [
            "product_name",
            "product_image",
            "product_price",
            "product_description",
        ]

        widgets = {
            "product_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter product name",
                    "required": True,
                }
            ),
            "product_image": forms.FileInput(
                attrs={
                    "class": "form-control",
                    "required": True,
                }
            ),
            "product_price": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter product price",
                    "required": True,
                }
            ),
            "product_description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter product description",
                    "rows": 5,
                }
            ),
        }


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter valid email",
                "required": True,
            }
        ),
        max_length=150,
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter password",
                "required": True,
            }
        )
    )

class BusinessManPasswordResetForm(forms.Form):
    email = forms.EmailField(
        max_length=150,
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your registered email",
            "required": True
        })
    )