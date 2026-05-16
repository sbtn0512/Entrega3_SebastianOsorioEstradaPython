from django import forms
from .models import Videojuego, Usuario

class CrearJuegoForm(forms.ModelForm):

    class Meta:
        model = Videojuego

        fields = [
            "nombre",
            "anio",
            "genero",
            "plataforma",
            "precio",
            "existencias",
            "cuenta_online"
        ]

        widgets = {

            "nombre": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "anio": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            # 🔥 CAMBIAR ESTOS
            "genero": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: Acción"
            }),

            "plataforma": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: PC"
            }),

            "precio": forms.TextInput(attrs={
                "class": "form-control",
                "id": "precioJuego"
            }),

            "existencias": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            "cuenta_online": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
        }
        
class UsuarioForm(forms.ModelForm):

    ROLES = [
        ("admin", "Administrador"),
        ("vendedor", "Vendedor"),
        ("cliente", "Cliente"),
    ]

    rol = forms.ChoiceField(
        choices=ROLES,
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    class Meta:

        model = Usuario

        fields = [
            "usuario",
            "clave",
            "rol"
        ]

        labels = {
            "usuario": "Usuario",
            "clave": "Contraseña",
            "rol": "Rol"
        }

        widgets = {

            "usuario": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "clave": forms.PasswordInput(attrs={
                "class": "form-control"
            }, render_value=True)
        }