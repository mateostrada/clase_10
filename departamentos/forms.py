#formularios
from django import forms
from departamentos.models import DepartamentosMedicos

class DepartamentosMedicosForm(forms.ModelForm):
    class Meta:
        model= DepartamentosMedicos
        fields=("nombre","nro_departamento", "email_dpto","nro_empleados")
        widgets={
            "nombre":forms.TextInput(attrs={"class":"form_control"}),
            "nro_departamento":forms.NumberInput(attrs={"class":"form_control"}),
            "email_dpto":forms.EmailInput(attrs={"class":"form_control"}),
            "nro_empleados":forms.NumberInput(attrs={"class":"form_control"})
        }






class DepartamentosMedicosform(forms.Form):#otra forma de haverlo
    pass   