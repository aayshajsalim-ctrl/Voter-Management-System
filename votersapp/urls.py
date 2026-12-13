from django.urls import path
from . import views
from .views import login_view

urlpatterns = [
    path('', views.home,name='home'),
    path('register/', views.register, name='register'),
    path('login_view/', login_view, name='login_view'),
    path('overview/', views.overview, name='overview'),
    path('about/', views.about, name='about'),
    path('candetail/', views.candetail, name='candetail'),
    path('feedback/', views.feedback, name='feedback'),
    path('vote/', views.vote, name='vote'),
]


