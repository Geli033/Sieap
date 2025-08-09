from django import forms
from django.contrib.auth.models import User
from .models import Usuario, Psicologo, Tutor, Alumno

class UsuarioForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)  # Para ocultar la contraseña al escribirla

    class Meta:
        model = Usuario
        fields = ['username', 'password', 'rol', 'alumno', 'tutor', 'psicologo']
        
    def save(self, commit=True):
        usuario = super().save(commit=False)
        if usuario.password:
            usuario.set_password(usuario.password)  # Encriptar la contraseña
        if commit:
            usuario.save()
        return usuario

class AdminLoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput())

class CustomLoginForm(forms.Form):
    username = forms.CharField(label='Correo', max_length=100)
    password = forms.CharField(widget=forms.PasswordInput, label='Contraseña')

class PsicologoForm(forms.ModelForm):
    class Meta:
        model = Psicologo
        fields = ['nombre', 'apellidoP', 'apellidoM', 'correo', 'telefono', 'carga_administrativa', 'turno', 'no_empleado']

class TutorForm(forms.ModelForm):
    class Meta:
        model = Tutor
        fields = ['noEmpleado', 'nombre', 'apellidoP', 'apellidoM', 'carrera', 'especialidad', 'anioEscolar', 'cuatrimestre', 'grupos', 'edificio', 'aula', 'cubo', 'correo']

class AlumnoForm(forms.ModelForm):
    class Meta:
        model = Alumno
        fields = ['matricula', 'nombre', 'apellidoP', 'apellidoM', 'carrera', 'cuatrimestre', 'correo', 'telefono', 'tutor']
