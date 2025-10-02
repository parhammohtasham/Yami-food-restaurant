from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import EmailValidator , MaxValueValidator , MinValueValidator
# Create your models here.

class Contact(models.Model):
    name=models.CharField(_("نام"), max_length=50)
    email=models.EmailField(_("ایمیل"), max_length=254,validators=[EmailValidator(message="please enter your correct email")])
    number=models.IntegerField(_("تعداد"), validators=[MinValueValidator(1), MaxValueValidator(5)])
    message=models.TextField(_("پیام"))
    time=models.DateTimeField(_("زمان ارسال پیام"), auto_now=True)

    def __str__(self):
        return self.name