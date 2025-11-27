from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='profiles_home'),  # note: top page also points here
    path('me/', views.profile_view, name='profile_view'),
    path('me/edit/', views.profile_edit, name='profile_edit'),
]
