from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet

from shopapp.models import Product, Order
from shopapp.serializers import ProductSerializer, OrderSerializer


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = (SearchFilter,
                       DjangoFilterBackend,
                       OrderingFilter,)
    search_fields = ('name', 'description')
    filterset_fields = [
        "name",
        "description",
        "price",
        "discount",
        "archived"
    ]
    ordering_fields = ['name',
                       'description',
                       'price',
                       'discount',
                       ]


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filter_backends = (SearchFilter,
                       DjangoFilterBackend,
                       OrderingFilter,
                       )
    search_fields = ("delivery_address", "promocode")
    filterset_fields = [
        "delivery_address",
        "promocode",
        "created_at",
        "user_id",
    ]
    ordering_fields = ['user_id', 'created_at', ]