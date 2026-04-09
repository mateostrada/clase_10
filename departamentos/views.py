from django.shortcuts import render
#views basadas en funciones 
from departamentos.models import DepartamentosMedicos
def home(request):#request guarda la info de cada usuario
    return render(request, "departamentos/index.html")

def departamentos_list(request):
    departamentos_q= DepartamentosMedicos.objects.all()#te devuelve todos los datos
    contexto={
        "departamentos_list":list(departamentos_q)
    }
    return render (request,"departamentos/departamentos_list.html", contexto)


def ver_departamento(request,nro_departamento):
    departamento= DepartamentosMedicos.objects.get(nro_departamento=nro_departamento)
    contexto={
        "departamento":departamento
    }
    return render(request,"departamentos/departamento_detail.html",contexto)
# Create your views here.