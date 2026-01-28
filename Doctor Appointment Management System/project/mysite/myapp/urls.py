from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('doctors/', views.doctors, name='doctors'),
    path('departments/', views.departments, name='departments'),
    path('doctorlogin/', views.doctorlogin, name='doctorlogin'),
    path('doctorsignup/', views.doctorsignup, name='doctorsignup'),
    path('patientlogin/', views.patientlogin, name='patientlogin'),
    path('patientsignup/', views.patientsignup, name='patientsignup'),
    path('doctordashboard/', views.doctordashboard, name='doctordashboard'),
    path('patientdashboard/', views.patientdashboard, name='patientdashboard'),
    path('viewbookingstatus/', views.viewbookingstatus, name='viewbookingstatus'),
    path('bookingpanel/', views.bookingpanel, name='bookingpanel'),
    
]