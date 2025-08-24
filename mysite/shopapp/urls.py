from django.urls import path
from .views import shop, prducts_list, create_product, orders_list, create_order

app_name = "shopapp"
urlpatterns = [
    path("", shop, name="index"),
    path('products/', prducts_list, name="product_list"),
    path('products/create/', create_product, name="product_create"),
    path('orders/', orders_list, name="orders_list"),
    path('orders/create/', create_order, name="order_create"),

]
