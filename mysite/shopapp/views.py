from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import render, reverse
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin

from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .forms import FileFieldForm
from shopapp.models import Product, Order, ProductImage
from .serializers import ProductSerializer, OrderSerializer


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


class ShopIndexView(View):
    def get(self, request):
        links_list = [
            {'url': 'products/', 'name': 'Список продуктов'},
            {'url': 'orders/', 'name': 'Список заказов'}
        ]
        products = Product.objects.all()
        context = {
            'title': 'Главная страница',
            'links': links_list,
            'products': products,
            'items': 1,
        }
        return render(request, 'shopapp/shop-index.html', context=context)


class ProductListView(ListView):
    template_name = 'shopapp/products_list.html'
    queryset = Product.objects.filter(archived=False)
    context_object_name = 'products'


class CreateProductView(PermissionRequiredMixin, CreateView):
    permission_required = ('shopapp.add_product')
    model = Product
    fields = 'name', 'description', 'price', 'discount', 'preview'
    success_url = reverse_lazy('shopapp:product_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ProductUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Product
    template_name_suffix = '_update_form'
    form_class = FileFieldForm

    def get_success_url(self):
        return reverse('shopapp:product_details', kwargs={'pk': self.object.pk})

    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        if user.is_superuser:
            return True
        return obj.created_by == user and user.has_perm('shopapp.change_product')

    def form_valid(self, form):
        files = form.cleaned_data["file_field"]
        for f in files:
            ProductImage.objects.create(
                product=self.object,
                image=f,
            )
        return super().form_valid(form)


class ProductDeleteView(DeleteView):
    model = Product
    success_url = reverse_lazy('shopapp:product_list')

    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class ProductDetailView(DetailView):
    template_name = 'shopapp/product-details.html'
    queryset = Product.objects.prefetch_related('images')
    context_object_name = 'product'


class ProductsDataExportView(View):
    def get(self, request) -> JsonResponse:
        products = Product.objects.order_by("pk").all()
        products_data = [
            {
                "pk": product.pk,
                "name": product.name,
                "price": product.price,
                "archived": product.archived,

            }
            for product in products
        ]
        return JsonResponse({"products": products_data})


class OrderListView(LoginRequiredMixin, ListView):
    template_name = 'shopapp/order_list.html'
    model = Order
    context_object_name = 'orders'


class OrderCreateView(CreateView):
    model = Order
    fields = "delivery_address", "promocode", "user", "products"
    success_url = reverse_lazy('shopapp:orders_list')


class OrderDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shopapp.view_order'
    template_name = 'shopapp/order-detail.html'
    model = Order
    context_object_name = 'order'


class OrderUpdateView(UpdateView):
    model = Order
    fields = 'delivery_address', 'promocode', 'user', 'products'
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse('shopapp:order_details', kwargs={'pk': self.object.pk})


class OrderDeleteView(DeleteView):
    model = Order
    success_url = reverse_lazy('shopapp:orders_list')


class OrdersDataExportView(UserPassesTestMixin, View):
    raise_exception = True

    def test_func(self):
        return self.request.user.is_staff

    def get(self, request) -> JsonResponse:
        orders = Order.objects.order_by("pk").all()
        orders_data = [
            {"pk": order.pk,
             "delivery_address": order.delivery_address,
             "promocode": order.promocode,
             "products": [product.id for product in order.products.all()],
             "user_id": order.user_id,
             }
            for order in orders
        ]
        return JsonResponse({"orders": orders_data})
