from django.db import models

# Create your models here.
class Movie(models.Model):
    title=models.CharField(max_length=200)
    year=models.IntegerField()
    about=models.TextField(default="good")
    poster=models.ImageField(upload_to="MEDIA")
    director=models.CharField(max_length=200)
    
