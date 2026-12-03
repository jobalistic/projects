from django.db import models
from django.contrib.auth.models import User

class BankAccount(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    acc_no = models.CharField(max_length = 10,default = "")
    acc_ball = models.DecimalField(max_digits = 12,decimal_places = 2,default = 0.00)
    phone = models.CharField(max_length = 11, default = "")
    email = models.EmailField(max_length = 128, default = "")
    address = models.CharField(max_length = 128, default = "")
    picture = models.ImageField(upload_to='images/',blank=True, null=True)

    def __str__(self):
        return self.user.username + self.acc_no
