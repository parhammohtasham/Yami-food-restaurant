from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator , MinValueValidator , MaxValueValidator , EmailValidator
# Create your models here.

class Reservation(models.Model):
    name=models.CharField(_("نام رزرو کننده"), max_length=100)
    email=models.EmailField(_("ایمیل"), max_length=254 ,blank=True,null=True, validators=[EmailValidator(message="please enter correct email")])
    phone=models.CharField(_("شماره تلفن"), max_length=13 , validators=[RegexValidator(regex=r'^(?:\+98|0)?9\d{9}$' , message='لطفا شماره همراه معتبر وارد کنید')])
    number=models.IntegerField(_("تعداد"),validators=[MinValueValidator(1),MaxValueValidator(7)],default=1)
    date=models.DateField(_("تاریخ"), auto_now=False, auto_now_add=False)
    time=models.TimeField(_("ساعت"), auto_now=False, auto_now_add=False)
    

    def save(self,*args,**kwargs):
        # normalize phone number before save
        phone=self.phone.replace(" "," ").replace("-","")
        if phone.startswith("09"):
            phone="+98" + phone[1:]
        elif phone.startswith("9") and len(phone)==10:
            phone="+98"+phone
        self.phone = phone
        super().save(*args,**kwargs)

    def __str__(self):
        return str(self.date)