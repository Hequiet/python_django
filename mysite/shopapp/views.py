from django.shortcuts import render

from shopapp.models import Product, Order


def shop(request):
    links_list = [
        {'url': 'products/', 'name': 'Список продуктов'},
        {'url': 'orders/', 'name': 'Список заказов'}
    ]

    context = {
        'title': 'Главная страница',
        'links': links_list
    }
    return render(request, 'shopapp/shop-index.html', context=context)

def prducts_list(request):
    """
    Список всех продуктов
    """
    products = Product.objects.all()
    context = {
        'title': 'Продукты',
        'products': products
    }
    return render(request, 'shopapp/products_list.html', context=context)

def orders_list(request):
    """
    Список заказов
    """
    orders = Order.objects.select_related('user').prefetch_related('products').all()
    context = {
        'title': 'Заказы',
        'orders': orders
    }
    return render(request, 'shopapp/order_list.html', context=context)

