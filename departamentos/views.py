from django.shortcuts import render,redirect
#views basadas en funciones 
from departamentos.forms import DepartamentosMedicosForm
from departamentos.models import DepartamentosMedicos

def departamentos_list(request):
    nombre= request.GET.get("nombre")
    departamentos_q= DepartamentosMedicos.objects.all()#te devuelve todos los datos
    if nombre is not None:
        departamentos_q= DepartamentosMedicos.objects.filter(
            nombre__icontains=nombre
        )
    contexto={
        "departamentos_list":list(departamentos_q)
    }
    return render (request,"departamentos/departamentos_lista.html", contexto)

def home(request):
    return render(request, "departamentos/home.html")

def ver_departamento(request,nro_departamento):
    departamento= DepartamentosMedicos.objects.get(nro_departamento=nro_departamento)
    contexto={
        "departamento":departamento
    }
    return render(request,"departamentos/departamentos_details.html",contexto)
#GET pedir info
#POST crear/editar info
#PUT actualizar info
#DELETE eliminar info

def crear_departamento(request):
    if request.method == "POST":
        form = DepartamentosMedicosForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("departamentos_list")
    else:
        form = DepartamentosMedicosForm()

    return render(request, "departamentos/departamento_create.html", {"form": form})
# Create your views here.