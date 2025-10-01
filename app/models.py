from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)


    def __str__(self):
        return self.name



class Aadhaar(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="aadhaar")
    aadhaar_number = models.CharField(max_length=12,unique=True)


    def __str__(self):
        return f"{self.user.name} - {self.aadhaar_number}"
