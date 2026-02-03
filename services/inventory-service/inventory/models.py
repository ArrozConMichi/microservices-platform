from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.FloatField()
    stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} (${self.price})"