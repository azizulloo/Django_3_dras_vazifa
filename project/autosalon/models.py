from django.db import models

# Create your models here.


class Car(models.Model):
    name=models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.name}"
    
    
    
class Brand(models.Model):
    title=models.CharField(max_length=50)
    color=models.CharField(max_length=15)
    price = models.IntegerField()
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    views=models.IntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)  
    updated = models.DateTimeField(auto_now=True)   
    
    car=models.ForeignKey(Car, on_delete=models.CASCADE) 
    published=models.BooleanField(default=True)  

    def __str__(self):
        return self.title