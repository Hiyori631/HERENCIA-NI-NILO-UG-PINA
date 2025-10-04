from django.db import models

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    ingredients = models.TextField()
    instructions = models.TextField()

class Story(models.Model):
    name = models.CharField(max_length=100)
    Description = models.TextField()
    Date = models.TextField()

    

    