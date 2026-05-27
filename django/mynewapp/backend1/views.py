from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("<h1>Hello, world. You're at the backend1 index.</h1>")

def my_account(request):
    return HttpResponse("<h1>This is the my account page.</h1>")

def home_page(request):
    return render(request, "index.html")