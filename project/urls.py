from django.contrib import admin
from django.urls import path
from project import views

urlpatterns=[
    path('dashboard/', views.index, name = "dashboard"),
    path('index/', views.index, name = "index"),
    path('login/',views.login_view,name = "login"),
    path('sign/',views.sign_up,name = "sign"),
    path('transfer/', views.transfer, name = "transfer"),
    path('deposit', views.deposit, name = "deposit"),
    path('withdraw/', views.withdraw, name = "withdraw"),
    path('logout/', views.logout, name = "logout"),
    ]

