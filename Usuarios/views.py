from django.shortcuts import render, redirect
from .forms import *
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout,  get_user_model
from django.contrib import messages
from django.utils import timezone
from .models import *
from django.shortcuts import get_object_or_404, redirect


def portal(request):
    return render(request, 'portal.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.rol == 'admin':
                messages.success(request, "Animal insertado correctamente.")
                return redirect('listar_cargadores')  # o la vista del panel admin
            elif user.rol == 'cliente':
                return redirect('insertar_reporte')  # vista para clientes
            else:
                return redirect('login')  # fallback
        else:
            return render(request, 'login.html', {'error': 'Credenciales incorrectas'})
    return render(request, 'login.html')

User = get_user_model()


def logout_view(request):
    logout(request)
    messages.success(request, "Has cerrado sesión correctamente.")
    return redirect('portal')  

def register_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.rol = 'cliente'
            user.save()

            user = authenticate(username=user.username, password=form.cleaned_data['password'])
            if user is not None:
                login(request, user)

                if user.is_superuser or user.rol == 'admin':
                    return redirect('listar_cargadores')
                elif user.rol == 'cliente':
                    return redirect('consultar_reporte_cliente')
                else:
                    return redirect('/')
            else:
                return redirect('/')
    else:
        form = RegistroForm()

    return render(request, 'register.html', {'form': form})


def insertar_cargador(request):
    if request.method == "POST":
        form = CargadorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_cargadores')
    else:
        form = CargadorForm()

    return render(request, "insertar_cargador.html", {"form": form})

def listar_cargadores(request):
    from .models import Cargador
    cargadores = Cargador.objects.all()
    return render(request, "listar_cargadores.html", {"cargadores": cargadores})

def insertar_reporte(request):
    if request.method == "POST":
        form = ReporteForm(request.POST, request.FILES)
        if form.is_valid():
            reporte = form.save(commit=False)
            reporte.usuario = request.user   # el cliente que lo crea
            reporte.save()
            return redirect('consultar_reporte_cliente')  # vista donde el cliente ve sus reportes
    else:
        form = ReporteForm()

    return render(request, "insertar_reporte.html", {"form": form, "modo": "insertar"})


def listar_reportes(request):
    from .models import Reporte
    reportes = Reporte.objects.all().order_by("-creado_en")
    return render(request, "listar_reportes.html", {"reportes": reportes})

#cliente
def consultar_reporte_cliente(request):
    # Filtra solo los reportes creados por el usuario actual
    reportes = Reporte.objects.filter(usuario=request.user).order_by('-creado_en')
    return render(request, "consultar_reporte_cliente.html", {"reportes": reportes})

#admin
def cambiar_estado_reporte(request, pk, nuevo_estado):
    reporte = get_object_or_404(Reporte, pk=pk)
    if nuevo_estado in ["pendiente", "en_proceso", "resuelto"]:
        reporte.estado = nuevo_estado
        reporte.save()
        messages.success(request, f"El reporte se marcó como {nuevo_estado}.")
    return redirect('listar_reportes')