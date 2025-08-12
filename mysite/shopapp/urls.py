from django.urls import path
from .views import shop

app_name = "shopapp"
urlpatterns = [
    path("", shop, name="index"),
    ]