from django.shortcuts import render
from django.views.generic import View,TemplateView
from django.http import HttpResponse

# Create your views here.
class Myclass(View):
    def get(self,request):
        return HttpResponse('<h1>This is H1 class based views</h1>')
    
class indexview(TemplateView):
    template_name = 'index.html'