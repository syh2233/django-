from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('create/<int:attraction_id>/', views.create_review, name='create'),
    path('my-reviews/', views.my_reviews, name='my_reviews'),
    path('<int:pk>/', views.review_detail, name='detail'),
    path('<int:pk>/edit/', views.edit_review, name='edit'),
    path('<int:pk>/delete/', views.delete_review, name='delete'),
]