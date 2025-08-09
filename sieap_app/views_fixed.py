from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Alumno, Psicologo, Tutor, Registro, Usuario
from .forms import PsicologoForm, CustomLoginForm, AlumnoForm, TutorForm

def psicologo_registro(request):
    if request.method == 'POST':
        form = PsicologoForm(request.POST)
        if form.is_valid():
            psicologo = form.save()
            
            registro = Registro.objects.create(
                alumno=None,  
                tutor=None,   #tutor
                psicologo=psicologo,
                fechaCita=None,  # 
                motivo="Registro de psicólogo",
                status='Completada'
            )
            messages.success(request, 'Psicólogo registrado exitosamente.')
            return redirect('iniciol')
    else:
        form = PsicologoForm()
    
    psicologos = Psicologo.objects.all()
    return render(request, 'psicologo.html', {'form': form, 'psicologos': psicologos})

def tutor_registro(request):
    if request.method == 'POST':
        form = TutorForm(request.POST)
        if form.is_valid():
            tutor = form.save()
            # 
            registro = Registro.objects.create(
                alumno=None,  # Tutor
                tutor=tutor,
                psicologo=None,  # Tutor 
                fechaCita=None,  # 
                motivo="Registro de tutor",
                status='Completada'
            )
            messages.success(request, 'Tutor registrado exitosamente.')
            return redirect('iniciol')
    else:
        form = TutorForm()
    
    tutores = Tutor.objects.all()
    return render(request, 'tutor.html', {'form': form, 'tutores': tutores})

def alumno_registro(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            alumno = form.save()
            
            registro = Registro.objects.create(
                alumno=alumno,
                tutor=alumno.tutor,  #
                psicologo=None,  #
                fechaCita=None,  # 
                motivo="Registro de alumno",
                status='Completada'
            )
            messages.success(request, 'Alumno registrado exitosamente.')
            return redirect('iniciol')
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

#Referencia a urls.py
def inicio_view(request):
    return render(request, 'iniciol.html')

def home_view(request):
    return render(request, 'iniciol.html')

def admin_login(request):
    return render(request, 'admin_login.html')

def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


def lista_registros(request):
    registros = Registro.objects.all().order_by('-fechaCreacion')
    return render(request, 'admin_dashboard.html', {'registros': registros})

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
