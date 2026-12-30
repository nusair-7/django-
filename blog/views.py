from django.http import HttpResponse
from django.shortcuts import render
from .models import BlogPost

def home(request):
    return HttpResponse("Hello from your Django Quest app!")

def blog_list(request):
    posts = BlogPost.objects.all().order_by("-created_at")
    return render(request, "blog/blog_list.html", {"posts": posts})
