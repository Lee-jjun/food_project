from django.db import models
import jsonfield

class Recipe(models.Model):
    name = models.CharField(max_length=200)
    ingredients = jsonfield.JSONField()  # ['egg', 'onion', 'milk']
    instructions = models.TextField()

    def __str__(self):
        return self.name