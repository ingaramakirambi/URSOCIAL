from django.db import models

# Create your models here.



class User(models.Model):
    regno = models.Int(max_length=9, unique=True)
    email = models.EmailField(unique=True)
    names = models.CharField(max_length=255)
    password = models.CharField(max_length=128)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return f"{self.names} ({self.regno})"