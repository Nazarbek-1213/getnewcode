from email.policy import default
from encodings.punycode import selective_find

from django.db import models
from django.contrib.auth.models import User
from datetime import datetime, timedelta

from django.db import models

from config.settings import EXPIRATION_TIME_EMAIL
from .serilaizers import *

from django.db import models
from django.contrib.auth.models import User

class VerifyPassword(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=4)
    is_active = models.BooleanField(default=False)
    expiration_time = models.DateTimeField()

    def __str__(self):
        return f'{self.user.username}:{self.code}'
    def save(self, *args,**kwargs):
        self.expiration_time=datetime.now()+timedelta(minutes=EXPIRATION_TIME_EMAIL)
        super().save(*args,**kwargs)
