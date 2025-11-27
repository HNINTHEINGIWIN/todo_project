from django.urls import path
from . import views

urlpatterns = [
    path('', views.contact_view, name='contact'),
    path('done/', views.contact_done, name='contact_done'),
]
