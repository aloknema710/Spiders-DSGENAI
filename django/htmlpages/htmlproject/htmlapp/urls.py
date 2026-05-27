from django.urls import path
from htmlapp import views

urlpatterns = [
    path('',views.index),
    path('contact',views.contact),
    path('about',views.about),
    path('profile',views.profile),
    path('dtl',views.dtl),
    path('static',views.static),
]