from django.db import models
from django.db import models

class Tugas(models.Model):
    judul = models.CharField(max_length=200)
    selesai = models.BooleanField(default=False)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul
# Create your models here.
