from django.db import models
class Employees(models.Model):
    First_name=models.CharField(max_length=30)
    Last_name=models.CharField(max_length=30)
    Company=models.CharField(max_length=30)
    Email=models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.First_name} {self.Last_name} {self.Company} {self.Email}"
