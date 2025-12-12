from django.urls import path
from . import views
from . import views_rest

app_name = 'admin_dashboard'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),

    # 用户管理
    path('users/', views.user_list, name='user_list'),
    path('users/<int:pk>/', views.user_detail, name='user_detail'),
    path('users/<int:pk>/delete/', views.user_delete, name='user_delete'),

    # 景点管理
    path('attractions/', views_rest.attraction_list, name='attraction_list'),
    path('attractions/create/', views_rest.attraction_create, name='attraction_create'),
    path('attractions/<int:pk>/', views_rest.attraction_detail, name='attraction_detail'),
    path('attractions/<int:pk>/edit/', views_rest.attraction_edit, name='attraction_edit'),
    path('attractions/<int:pk>/activate/', views_rest.attraction_activate, name='attraction_activate'),
    path('attractions/<int:pk>/deactivate/', views_rest.attraction_deactivate, name='attraction_deactivate'),
    path('attractions/<int:pk>/delete/', views_rest.attraction_delete, name='attraction_delete'),

    # 预约管理
    path('bookings/', views_rest.booking_list, name='booking_list'),
    path('bookings/<int:pk>/', views_rest.booking_detail, name='booking_detail'),
    path('bookings/<int:pk>/confirm/', views_rest.booking_confirm, name='booking_confirm'),
    path('bookings/<int:pk>/cancel/', views_rest.booking_cancel, name='booking_cancel'),

    # 评价管理
    path('reviews/', views_rest.review_list, name='review_list'),
    path('reviews/<int:pk>/', views_rest.review_detail, name='review_detail'),
    path('reviews/<int:pk>/approve/', views_rest.review_approve, name='review_approve'),
    path('reviews/<int:pk>/reject/', views_rest.review_reject, name='review_reject'),
    path('reviews/<int:pk>/delete/', views_rest.review_delete, name='review_delete'),

    # 数据统计
    path('statistics/', views_rest.statistics, name='statistics'),
    path('statistics/users/', views_rest.user_statistics, name='user_statistics'),
    path('statistics/bookings/', views_rest.booking_statistics, name='booking_statistics'),
    path('statistics/revenue/', views_rest.revenue_statistics, name='revenue_statistics'),
]