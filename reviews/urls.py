from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_review, name='add_review'),
    path('reviews/', views.review_list, name='review_list'),
]