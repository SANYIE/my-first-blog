from . import views

app_name = 'project1'

from django.urls import path

urlpatterns = [
    path('', views.home, name = 'home'),
    path('display/', views.display, name ='display'),
    path('add_task/', views.add_task, name ='add_task'),
    path('register/', views.register, name ='register'),
    path('login_view/', views.login_view, name ='login_view'),
]
