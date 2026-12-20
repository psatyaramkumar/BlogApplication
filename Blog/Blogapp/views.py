from django.shortcuts import render, redirect

from .models import Blog
from .forms import BlogForm
# Create your views here.

# Create a Home Page

def home_view(request):
    return render(request,'Blogapp/home.html')


# Create a post Form

def create_view(request):
    form = BlogForm()
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('blog_list')
    return render(request,'Blogapp/blogcreate.html',{'form':form})

def blog_list(request):
    blog = Blog.objects.all()
    return render(request,'Blogapp/bloglist.html',{'blogs':blog})

def update_view(request,blog_id):
    blog = Blog.objects.get(blog_id=blog_id)
    form = BlogForm()
    if request.method == "POST":
        form = BlogForm(request.POST,instance=blog)
        if form.is_valid():
            form.save()
            return redirect('blog_list')
    return render(request,'Blogapp/blogcreate.html',{'form':form})
def blog_details(request,blog_id):
    blog = Blog.objects.get(blog_id=blog_id)
    return render(request,'Blogapp/blogdetails.html',{'blog':blog})

