from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.all_doctors, name='all_doctors'),
    path('treatments/', views.treatments_list, name='treatments'),
    path('book/', views.treatment_cards, name='treatment_cards'),
    path('doctors/<int:treatment_id>/', views.doctors_by_treatment, name='doctors_by_treatment'),
    path('appointment/<int:doctor_id>/<int:treatment_id>/', views.book_appointment, name='book_appointment'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_user, name='logout'),
]