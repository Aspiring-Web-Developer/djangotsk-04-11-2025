from django.db import models

# Create your models here.
class Book_Models(models.Model):
    title=models.CharField()
    author=models.CharField()
    published_year=models.IntegerField()
    price=models.FloatField()
