from django.urls import path
from .views import shop, prducts_list, orders_list

app_name = "shopapp"
urlpatterns = [
    path("", shop, name="index"),
    path('products/', prducts_list, name="product_list"),
    path('orders/', orders_list, name="orders_list"),
    ]