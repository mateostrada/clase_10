from django.contrib import admin
from departamentos.models import DepartamentosMedicos



#admin.site.register(DepartamentosMedicos)



@admin.register(DepartamentosMedicos)
class DepartamentosMedicosAdmin(admin.ModelAdmin):
    #COLUMNAS visibles de la lista del modelo
    list_display=("nombre","nro_departamento", "email_dpto")
# columnas con enlaces clickables parar entrar en el detalle del registr0
    list_display_links=("nombre",)
    #CAMPOS por los que pueden buscar
    search_fields=("nro_departamentos",)
    #filtros laterales
    list_filter=("fecha_de_creacion",)
    #orden por defecto
    ordering=("nro_departamento", "nombre")
    #campos de solo lectura
    readonly_fields=("fecha_de_creacion", )
# Register your models here.
