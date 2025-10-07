"""
В этом модуле лежат различные наборы представлений.

Разные View интернет-магазина: по товарам, заказам и тд
"""
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet

from shopapp.models import Product, Order
from shopapp.serializers import ProductSerializer, OrderSerializer
from drf_spectacular.utils import extend_schema, OpenApiResponse


@extend_schema(description='Product view CRUD')
class ProductViewSet(ModelViewSet):
    """
    Набор представлений для действий над Product
    Полный CRUD для сущностей товара
    """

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

    @extend_schema(
        summary='Get one product by ID',
        description='Retrieves **product**, returns 404 if not found',
        responses={
            200: ProductSerializer,
            404: OpenApiResponse(description='Empty response, product by ID not found')}
    )
    def retrieve(self, *args, **kwargs):
        return super().retrieve(*args, **kwargs)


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
