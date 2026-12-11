from django.db import models

# Create your models here.
class Product(models.Model):

    id = models.AutoField(primary_key=True)

    name = models.CharField(max_length=150)

    description = models.TextField()

    price = models.IntegerField()

    stock = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name