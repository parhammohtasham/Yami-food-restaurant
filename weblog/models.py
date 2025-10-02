from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User
# Create your models here.
class Weblog(models.Model):
    title=models.CharField(_("عنوان"), max_length=50)
    summary=models.CharField(_("خلاصه"), max_length=200)
    content=models.TextField(_("متن"))
    author=models.ForeignKey( User, verbose_name=_("نویسنده"), on_delete=models.CASCADE)
    published_date=models.DateTimeField(_("تاریخ انتشار"), auto_now=False, auto_now_add=True)
    image=models.ImageField(_("تصویر"), upload_to="weblog/")
    category=models.ForeignKey("Category", verbose_name=_("دسته بندی"), related_name="weblog" ,on_delete=models.CASCADE)
    tags=models.ManyToManyField("Tag", related_name="weblog", verbose_name=_("تگ ها"),blank=True)
    
    def __str__(self):
        return f"{self.title} from {self.author.username}"
    

class Category(models.Model):
    title=models.CharField(_("عنوان"), max_length=20)
    slug=models.SlugField(_("عنوان لاتین"), max_length=20)
    


    def __str__(self):
        return self.title
    

class Tag(models.Model):
    title=models.CharField(_("عنوان"), max_length=10)
    slug=models.SlugField(_("اسلاگ"))

    def __str__(self):
        return self.title
    

class Comment(models.Model):
    name=models.CharField(_("نام"), max_length=50)
    email=models.EmailField(_("ایمیل"), max_length=254)
    message=models.TextField(_("متن نظر"))
    date=models.DateTimeField(_("زمان"), auto_now=False, auto_now_add=True)
    weblog=models.ForeignKey("Weblog", related_name="comments" ,verbose_name=_("وبلاگ"), on_delete=models.CASCADE)

    def __str__(self):
        return self.email