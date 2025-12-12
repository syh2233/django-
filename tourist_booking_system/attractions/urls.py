from django.urls import path
from . import views

app_name = 'attractions'

urlpatterns = [
    path('', views.attraction_list, name='list'),
    path('<int:pk>/', views.attraction_detail, name='detail'),
    path('category/<slug:category>/', views.attraction_by_category, name='category'),
]