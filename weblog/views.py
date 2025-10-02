from django.shortcuts import render , redirect
from .models import *
from .forms import CommentForm
from django.core.paginator import Paginator
from django.db.models import Q
# Create your views here.

def blog_list(request):
    blogs=Weblog.objects.all()
    paginator=Paginator(blogs,3)
    page_number=request.GET.get('page')
    blog_list=paginator.get_page(page_number)
    
    return render(request,'weblogs/blog.html',{"blogs":blog_list})

def blog_detail(request,id):
    blog=Weblog.objects.get(id=id)
    categories=Category.objects.all()
    tags=Tag.objects.all().filter(weblog=blog)
    recents=Weblog.objects.all().order_by("-published_date")[:4]
    comments=Comment.objects.all().filter(weblog=blog)


    
    if request.method == 'POST':
        form=CommentForm(request.POST)
        if form.is_valid():
            new_name=form.cleaned_data['name']
            new_email=form.cleaned_data['email']
            new_message=form.cleaned_data['message']

            new_comment=Comment(name=new_name , email=new_email , message=new_message , weblog=blog)
            new_comment.save()
            return redirect('weblog:blog_detail' , id=blog.id)
    form=CommentForm()

    context={
        'blog':blog ,
        'categories':categories ,
        'tags':tags,
        'recents':recents,
        'comments':comments
    }
    return render(request,'weblogs/blog-details.html',context)

def blog_tag(request , tag):
    blogs=Weblog.objects.filter(tags__slug=tag)
    context={
        'blogs':blogs
    }
    return render(request,'weblogs/blog.html',context)


def blog_category(request,category):
    blogs=Weblog.objects.filter(category__slug=category)
    context={'blogs':blogs}
    return render(request,'weblogs/blog.html',context)


def search(request):
    if request.method == 'GET':
        query=request.GET.get('search')
    blogs=Weblog.objects.filter(Q(title__icontains=query) | Q(content__icontains=query))

    context={'blogs':blogs , }
    return render(request,'weblogs/blog.html',context)