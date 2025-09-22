from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('orders/', views.orders, name='orders'),
    path('orders/filter/', views.filter_orders, name='filter_orders'),
    path('orders/export/', views.export_orders, name='export_orders'),
    path('update-chart/', views.update_chart, name='update_chart'),
    path('update-activities/', views.update_activities, name='update_activities'),
]