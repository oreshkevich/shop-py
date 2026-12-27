from django.urls import path
from .views import catalog, orders, order_create, product_detail

urlpatterns = [
    path('', catalog, name='catalog'),
    path('orders/', orders, name='orders'),
    path('order_create/', order_create, name='order_create'),
    path('order_create/<int:product_id>/', order_create, name='order_create'),
    path('product/<int:product_id>/', product_detail, name='product_detail'),
]