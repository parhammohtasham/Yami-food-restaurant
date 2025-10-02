from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.

class Foods(models.Model):
    FOOD_TYPE=[
        ("drinks","drinks"),
        ("lunch", "lunch"),
        ("dinner","dinner")
    ]
    name=models.CharField(_("نام"), max_length=15)
    description=models.CharField(_("توضیحات"), max_length=50)
    rate=models.IntegerField(_("امتیاز") , default=0)
    price=models.DecimalField(_("قیمت"), max_digits=4, decimal_places=2, default=0.0)
    published_date=models.DateField(_("تاریخ انتشار"), auto_now_add=True)
    photo=models.ImageField(_("تصویر"), upload_to="foods/" , default="images/img-09.jpg")
    type=models.CharField(_("دسته بندی غذا"), max_length=10 , choices=FOOD_TYPE , default="drinks")
    
    def __str__(self):
        return self.name

class Gallery(models.Model):
    photo=models.ImageField(_("تصویر گالری"), upload_to="gallery/")