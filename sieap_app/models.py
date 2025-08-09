from django.contrib.auth.models import User
from django.db import models
from django.conf import settings

class Tutor(models.Model):
    noEmpleado = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    apellidoP = models.CharField(max_length=100)
    apellidoM = models.CharField(max_length=100, blank=True, null=True)
    carrera = models.CharField(max_length=50)
    especialidad = models.CharField(max_length=50)
    anioEscolar = models.PositiveIntegerField()
    cuatrimestre = models.CharField(max_length=50)
    grupos = models.CharField(max_length=100, blank=True, null=True)
    edificio = models.CharField(max_length=10)
    aula = models.CharField(max_length=10)
    cubo = models.CharField(max_length=10)
    fechaCreacion = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=True)  # Activo = True, Inactivo = False
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tutores')
    correo = models.CharField(max_length=254, unique=True) 
    def __str__(self):
        return f"{self.nombre} {self.apellidoP}"

class Psicologo(models.Model):
    nombre = models.CharField(max_length=100)
    apellidoP = models.CharField(max_length=100)
    apellidoM = models.CharField(max_length=100)
    correo = models.EmailField(max_length=254)
    telefono = models.CharField(max_length=15)
    carga_administrativa = models.CharField(max_length=200)
    turno = models.CharField(max_length=20, choices=[('Matutino', 'Matutino'), ('Vespertino', 'Vespertino')])
    no_empleado = models.CharField(max_length=50)  # Agregado
    status = models.BooleanField(default=True)  # Activo = True, Inactivo = False
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='psicologos')
class Alumno(models.Model):
    matricula = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    apellidoP = models.CharField(max_length=100, blank=True, null=True) 
    apellidoM = models.CharField(max_length=100, blank=True, null=True)
    carrera = models.CharField(max_length=50)
    cuatrimestre = models.CharField(max_length=50, blank=True, null=True)
    correo = models.EmailField(unique=True, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    tutor = models.ForeignKey(Tutor, on_delete=models.SET_NULL, null=True, blank=True)  # Añadir este campo
    fechaCreacion = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=True)  # Activo = True, Inactivo = False
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='alumnos') 
    

    def __str__(self):
        return f"{self.nombre} {self.apellidoP}"

class Registro(models.Model):
    STATUS_CHOICES = [
        ('Pendiente', 'Pendiente'),
        ('Completada', 'Completada'),
        ('Cancelada', 'Cancelada'),
    ]

    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE)
    psicologo = models.ForeignKey(Psicologo, on_delete=models.SET_NULL, blank=True, null=True)
    fechaCita = models.DateTimeField()
    motivo = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pendiente')
    observaciones = models.TextField(blank=True, null=True)
    fechaCreacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cita: {self.alumno} - {self.tutor} - {self.fechaCita}"

from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

class UsuarioManager(BaseUserManager):
    def create_user(self, username, password=None, rol='Alumno', tutor=None, psicologo=None, **extra_fields):
        if not username:
            raise ValueError('El nombre de usuario debe ser proporcionado')
        user = self.model(username=username, rol=rol, **extra_fields)
        user.set_password(password)  # Encriptar la contraseña
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('rol', 'Admin')  # El rol por defecto para superusuario es Admin
        return self.create_user(username, password, **extra_fields)

from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    ROL_CHOICES = [
        ('Alumno', 'Alumno'),
        ('Tutor', 'Tutor'),
        ('Psicologo', 'Psicologo'),
        ('Admin', 'Admin'),
    ]
    rol = models.CharField(max_length=10, choices=ROL_CHOICES, default='Alumno')
    fechaCreacion = models.DateTimeField(auto_now_add=True)
    alumno = models.ForeignKey('Alumno', on_delete=models.CASCADE, blank=True, null=True, related_name='usuario_alumno')
    tutor = models.ForeignKey('Tutor', on_delete=models.CASCADE, blank=True, null=True, related_name='usuario_tutor')
    psicologo = models.ForeignKey('Psicologo', on_delete=models.CASCADE, blank=True, null=True, related_name='usuario_psicologo')

    # Relacionando los grupos y permisos para evitar el conflicto de nombres
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='usuario_set',  # Cambiar el related_name
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='usuario_set',  # Cambiar el related_name
        blank=True
    )

    def __str__(self):
        return self.username

from django import forms
from .models import Usuario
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
    
    from django.contrib.auth import authenticate, login, logout
def clean_rol(self):
    rol = self.cleaned_data.get('rol')
    if rol not in [choice[0] for choice in Usuario.ROL_CHOICES]:
        raise forms.ValidationError('Rol inválido')
    return rol
class PsicologoForm(forms.ModelForm):
    class Meta:
        model = Psicologo
        fields = ['nombre', 'apellidoP', 'apellidoM', 'correo', 'telefono', 'carga_administrativa', 'turno','no_empleado']
        