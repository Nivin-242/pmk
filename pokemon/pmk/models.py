from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class products(models.Model):
    name=models.CharField(max_length=30)
    details=models.CharField(max_length=1000)
    price=models.DecimalField(max_digits=6,decimal_places=2)
    added=models.DateField()
    image=models.ImageField(upload_to='products',blank=True,null=True)

    def __str__(self):
        return self.name
    
class register(AbstractUser):
    name=models.CharField(max_length=100,default="")
    age=models.IntegerField(default=0)

    def __str__(self):
        return self.username
    

