from django.core.exceptions import PermissionDenied
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views import View
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView

from shopapp.models import Product, Order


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
            'products': products
        }
        return render(request, 'shopapp/shop-index.html', context=context)

class ProductListView(ListView):
    template_name = 'shopapp/products_list.html'
    queryset = Product.objects.filter(archived=False)
    context_object_name = 'products'


class CreateProductView(PermissionRequiredMixin, CreateView):
    permission_required = ('shopapp.add_product')
    model = Product
    fields = 'name', 'description', 'price', 'discount'
    success_url = reverse_lazy('shopapp:product_list')
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class ProductUpdateView(UpdateView):
    model = Product
    fields = 'name', 'description', 'price', 'discount'
    template_name_suffix = '_update_form'
    def get_success_url(self):
        return reverse('shopapp:product_details', kwargs={'pk': self.object.pk})

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        user = request.user
        if user.is_superuser:
            return super().dispatch(request, *args, **kwargs)
        if not (obj.created_by == user and user.has_perm('shopapp.change_product')):
            raise PermissionDenied(
                f"Вы можете редактировать только свои продукты, "
                "и только если у вас есть соответствующее разрешение."

            )
        return super().dispatch(request, *args, **kwargs)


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
    model = Product
    context_object_name = 'product'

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

