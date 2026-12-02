from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.contrib import admin
from django.conf import settings

# مدل مقاله
class Articles(models.Model):
    title = models.CharField(max_length=150, verbose_name='عنوان')
    body = models.TextField(verbose_name='متن')
    date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='نویسنده')

    def get_absolute_url(self):
        return reverse('detail', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = 'مقاله'
        verbose_name_plural = 'مقالات'

    def __str__(self):
        return self.title