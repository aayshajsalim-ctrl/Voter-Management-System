from django.db import models
from django.contrib.auth.hashers import make_password

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)  # emails should be unique for login
    password = models.CharField(max_length=128)  # use 128 to store hashed passwords

    def save(self, *args, **kwargs):
        # Hash the password before saving if not already hashed
        if not self.password.startswith('pbkdf2_sha256$'):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
