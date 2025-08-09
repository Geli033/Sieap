from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db import transaction
from django.http import HttpResponseRedirect
from .models import Alumno, Psicologo, Tutor, Registro, Usuario
from .forms import PsicologoForm, CustomLoginForm, AlumnoForm, TutorForm

def psicologo_registro(request):
    if request.method == 'POST':
        form = PsicologoForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    correo = form.cleaned_data['correo']
                    password = 'temp123'
                    
                    if Usuario.objects.filter(username=correo).exists():
                        messages.error(request, 'El correo ya está registrado.')
                        return render(request, 'psicologo.html', {'form': form, 'psicologos': Psicologo.objects.all()})
                    
                    usuario = Usuario.objects.create_user(
                        username=correo,
                        password=password,
                        rol='Psicologo'
                    )
                    
                    psicologo = form.save(commit=False)
                    psicologo.usuario = usuario
                    psicologo.save()
                    
                    messages.success(request, 'Psicólogo registrado exitosamente.')
                    return redirect('psicologo')
            except Exception as e:
                messages.error(request, f'Error al registrar: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = PsicologoForm()
    
    psicologos = Psicologo.objects.all()
    return render(request, 'psicologo.html', {'form': form, 'psicologos': psicologos})

def tutor_registro(request):
    if request.method == 'POST':
        form = TutorForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    correo = form.cleaned_data['correo']
                    password = 'temp123'
                    
                    if Usuario.objects.filter(username=correo).exists():
                        messages.error(request, 'El correo ya está registrado.')
                        return render(request, 'tutor.html', {'form': form, 'tutores': Tutor.objects.all()})
                    
                    usuario = Usuario.objects.create_user(
                        username=correo,
                        password=password,
                        rol='Tutor'
                    )
                    
                    tutor = form.save(commit=False)
                    tutor.usuario = usuario
                    tutor.save()
                    
                    messages.success(request, f'Tutor {tutor.nombre} registrado exitosamente.')
                    return redirect('tutor')
            except Exception as e:
                messages.error(request, f'Error al registrar: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = TutorForm()
    
    tutores = Tutor.objects.all()
    return render(request, 'tutor.html', {'form': form, 'tutores': tutores})

def alumno_registro(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    correo = form.cleaned_data['correo']
                    password = 'temp123'
                    
                    if Usuario.objects.filter(username=correo).exists():
                        messages.error(request, 'El correo ya está registrado.')
                        return render(request, 'alumno.html', {'form': form, 'alumnos': Alumno.objects.all(), 'tutores': Tutor.objects.all()})
                    
                    usuario = Usuario.objects.create_user(
                        username=correo,
                        password=password,
                        rol='Alumno'
                    )
                    
                    alumno = form.save(commit=False)
                    alumno.usuario = usuario
                    alumno.save()
                    
                    # Crear registro para mostrar en registros_lista
                    tutor = form.cleaned_data.get('tutor')
                    if tutor:
                        registro = Registro.objects.create(
                            alumno=alumno,
                            tutor=tutor,
                            psicologo=None,
                            fechaCita=None,
                            motivo=f"Registro de alumno: {alumno.nombre} {alumno.apellidoP}",
                            status='Completada'
                        )
                    
                    messages.success(request, 'Alumno registrado exitosamente.')
                    return redirect('alumno')
            except Exception as e:
                messages.error(request, f'Error al registrar: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = AlumnoForm()
    
    alumnos = Alumno.objects.all()
    tutores = Tutor.objects.all()
    return render(request, 'alumno.html', {'form': form, 'alumnos': alumnos, 'tutores': tutores})

def alumno_lista(request):
    alumnos = Alumno.objects.all()
    return render(request, 'alumno.html', {'alumnos': alumnos})

def registros_tutores(request):
    tutores = Tutor.objects.all()
    return render(request, 'tutor.html', {'tutores': tutores})

def login_view(request):
    if request.method == 'POST':
        form = CustomLoginForm(request.POST)
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('iniciol')
        else:
            messages.error(request, 'Credenciales inválidas')
    else:
        form = CustomLoginForm()
    
    return render(request, 'loginn.html', {'form': form})

# 
def inicio_view(request):
    registros = Registro.objects.select_related('alumno', 'tutor', 'psicologo').all().order_by('-id')
    alumnos = Alumno.objects.select_related('usuario', 'tutor').all().order_by('-id')
    tutores = Tutor.objects.select_related('usuario').all().order_by('-id')
    psicologos = Psicologo.objects.select_related('usuario').all().order_by('-id')
    
    context = {
        'registros': registros,
        'alumnos': alumnos,
        'tutores': tutores,
        'psicologos': psicologos,
    }
    return render(request, 'iniciol.html', context)

def home_view(request):
    return render(request, 'iniciol.html')

def admin_login(request):
    return render(request, 'admin_login.html')

def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

def lista_registros(request):
    # Obtener todos los registros con información relacionada
    registros = Registro.objects.select_related('alumno', 'tutor', 'psicologo').all().order_by('-fechaCreacion')
    
    # Si no hay registros,  para pruebas
    if not registros.exists():
        # Crear registros  si no existen
        try:
            # Obtener algunos alumnos y tutores existentes
            alumnos = Alumno.objects.all()[:3]
            tutores = Tutor.objects.all()[:3]
            psicologos = Psicologo.objects.all()[:2]
            
            if alumnos.exists() and tutores.exists():
                for i, alumno in enumerate(alumnos):
                    tutor = tutores[i % len(tutores)]
                    psicologo = psicologos[i % len(psicologos)] if psicologos.exists() else None
                    
                    Registro.objects.create(
                        alumno=alumno,
                        tutor=tutor,
                        psicologo=psicologo,
                        fechaCita=None,
                        motivo=f"Registro de prueba #{i+1}",
                        status='Completada'
                    )
                
                registros = Registro.objects.select_related('alumno', 'tutor', 'psicologo').all().order_by('-fechaCreacion')
                
        except Exception as e:
            messages.warning(request, f"Error al crear registros de ejemplo: {str(e)}")
    
    return render(request, 'registros_lista.html', {'registros': registros})

def eliminar_tutor(request, tutor_id):
    tutor = get_object_or_404(Tutor, id=tutor_id)
    tutor.delete()
    messages.success(request, 'Tutor eliminado exitosamente.')
    return redirect('tutor')

def eliminar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    alumno.delete()
    messages.success(request, 'Alumno eliminado exitosamente.')
    return redirect('alumno')

def eliminar_psicologo(request, id):
    psicologo = get_object_or_404(Psicologo, id=id)
    psicologo.delete()
    messages.success(request, 'Psicólogo eliminado exitosamente.')
    return redirect('psicologo')
