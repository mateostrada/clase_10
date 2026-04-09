from django.db import models
class DepartamentosMedicos(models.Model):
    nombre= models.CharField(max_length=50)
    nro_departamento= models.IntegerField(unique=True)
    nro_empleados= models.IntegerField(null=True)
    fecha_de_creacion=models.DateField(auto_now_add=True)
    email_dpto=models.EmailField()

    def __str__(self):
        return f" depatamento: {self.nombre} / Nro : {self.nro_departamento}"
    
#python manage.py makemigrations revisa si models se modifico y lo pasa a migartions y lo escribe en sql
#python manage.py migrate