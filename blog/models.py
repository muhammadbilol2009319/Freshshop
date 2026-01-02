from django.db import models

# Create your models here.
class Home(models.Model):
    name=models.CharField(max_length=20)
    img=models.ImageField(upload_to='Category/')
    text=models.TextField()

    def __str__(self):
        return self.name

class Shop(models.Model):
    title=models.CharField(max_length=200)
    img = models.ImageField(upload_to='Shop/')
    text = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

class Gallery(models.Model):
    name=models.CharField(max_length=20)
    img=models.ImageField(upload_to='Gallery/')
    text=models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=3)
    def __str__(self):
        return self.name


class Contact(models.Model):
    name=models.CharField(max_length=20)
    img = models.ImageField(upload_to='Gallery/',blank=True, null=True)

    def __str__(self):
        return self.name