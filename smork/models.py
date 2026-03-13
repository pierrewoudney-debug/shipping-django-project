from django.db import models

class Package(models.Model):

    client_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    description = models.TextField()
    weight = models.FloatField()
    destination = models.CharField(max_length=200)
    arrival_date = models.DateField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.client_name