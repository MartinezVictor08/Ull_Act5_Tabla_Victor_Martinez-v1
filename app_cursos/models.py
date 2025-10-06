from django.db import models

# Create your models here.
class cursos(models.Model):
    nombrecurso= models.CharField(max_length=100)
    Costo= models.FloatField()
    descripcion= models.TextField()

    def __str__(self):
        return f"{self.nombrecurso} {self.descripcion}"
