from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cart/', views.cart, name='cart'),
    path('add_cart/<int:id>/', views.add_cart, name='add_cart'),
    path('plus_or_minus/<int:id>/', views.plus_or_minus, name='plus_or_minus'),
    path('remove_product/<int:id>/', views.remove_product, name='remove_product'),
    path('clear_cart/', views.clear_cart, name='clear_cart')
]