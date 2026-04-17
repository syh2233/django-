from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('', views.booking_list, name='list'),
    path('create/<int:attraction_id>/', views.create_booking, name='create'),
    path('check-duplicate/<int:attraction_id>/', views.check_duplicate_booking, name='check_duplicate'),
    path('pay/<int:pk>/', views.pay_booking, name='pay'),
    path('pay/<int:pk>/confirm/', views.confirm_payment, name='confirm_payment'),
    path('<int:pk>/', views.booking_detail, name='detail'),
    path('<int:pk>/cancel/', views.cancel_booking, name='cancel'),
]
