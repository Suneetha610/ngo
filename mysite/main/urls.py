from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('donate/', views.donate, name='donate'),
    path('contact/', views.contact, name='contact'),

    # ------ NEW PROGRAM PAGES ------
    path('education/', views.education, name='education'),
    path('kitchen/', views.kitchen, name='kitchen'),
    path('women/', views.women, name='women'),

    # ------ INTERNSHIP PAGE ------
    path('internship/', views.internship, name='internship'),
    path('thankyou/', views.thankyou, name='thankyou'),

]
