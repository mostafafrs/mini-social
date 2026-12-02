from django.db import models
from django.contrib.auth.models import AbstractUser
class CustomUser(AbstractUser):
    email = models.EmailField(verbose_name="آدرس ایمیل", unique=True)
    
    def __str__(self):
        return self.username 
# Create your models here.
