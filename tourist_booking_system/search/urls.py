from django.urls import path
from . import views

app_name = 'search'

urlpatterns = [
    path('', views.search_home, name='home'),
    path('search/', views.search, name='search'),
    path('suggestions/', views.search_suggestions, name='suggestions'),
    path('history/', views.search_history, name='history'),
    path('popular/', views.popular_searches, name='popular'),
    path('clear-history/', views.clear_search_history, name='clear_history'),
]