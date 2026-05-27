from django.urls import path
from learnapp import views

urlpatterns = [
    path('',views.home),
    path('profile',views.profile),
    path('update',views.update),
]