from django.db import models

# Create your models here.
class User(models.Model):
    id = models.AutoField(primary_key=True)

    username = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    email = models.CharField(
        max_length=150,
        null=True,
        blank=True
    )
    age = models.IntegerField(
        null=True,
        blank=True
    )
    city = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    class Meta:
        db_table = 'users'
        managed = False

    def __str__(self):
        return self.username or str(self.id)
