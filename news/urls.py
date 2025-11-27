from django.urls import path
from . import views

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('add/', views.article_create, name='article_create'),
    path('<int:pk>/', views.article_detail, name='article_detail'),
    path('edit/<int:pk>/', views.article_edit, name='article_edit'),
    path('delete/<int:pk>/', views.article_delete, name='article_delete'),
]
