from django import forms  # Importamos el módulo de formularios de Django

# -----------------------------------------------------
# Formulario para enviar comentarios sobre un juego
# -----------------------------------------------------
class GameCommentForm(forms.Form):
    # Campo de texto obligatorio para escribir el comentario
    comentario = forms.CharField(
        required=True,  # Este campo debe tener contenido (no se permite enviar vacío)
        label='',       # No se mostrará una etiqueta textual (usamos placeholder)
        widget=forms.Textarea(attrs={  # El widget define cómo se representa el campo en HTML
            'class': 'form-control',               # Clase Bootstrap para estilos
            'placeholder': 'Escribe tu comentario aquí...',  # Texto de ayuda
            'rows': 3                              # Altura inicial del textarea
        }),
    )

# -----------------------------------------------------
# Formulario para valorar un juego entre 0 y 5
# -----------------------------------------------------
class GameRatingForm(forms.Form):
    # Campo de número entero obligatorio, entre 0 y 5
    puntuacion = forms.IntegerField(
        required=True,
        min_value=0,   # Valor mínimo permitido
        max_value=5,   # Valor máximo permitido
        label='Valoración (0 a 5)',  # Etiqueta que aparece encima del campo
        widget=forms.NumberInput(attrs={
            'class': 'form-control',              # Clase Bootstrap para estilos
            'placeholder': 'Ej: 4'                # Ejemplo dentro del input
        }),
    )

# -----------------------------------------------------
# Formulario para editar la configuración del perfil del usuario
# -----------------------------------------------------
from django import forms

class PerfilUsuarioForm(forms.Form):
    alias = forms.CharField(
        max_length=100,
        required=False,
        label='Alias visible',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    tipo_letra = forms.ChoiceField(
        choices=[
            ('Arial', 'Arial'),
            ('Times New Roman', 'Times New Roman'),
            ('Courier', 'Courier'),
            ('Verdana', 'Verdana'),
            ('Georgia', 'Georgia'),
            ('Tahoma', 'Tahoma'),
            ('Helvetica', 'Helvetica'),
            ('Comic Sans MS', 'Comic Sans MS')
        ],
        label='Tipo de letra',
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    tamano_letra = forms.ChoiceField(
        choices=[
            ('10px', 'Muy Pequeño'),
            ('14px', 'Pequeño'),
            ('18px', 'Mediano'),
            ('22px', 'Grande'),
            ('26px', 'Muy Grande')
        ],
        label='Tamaño de letra',
        widget=forms.Select(attrs={'class': 'form-select'})
    )