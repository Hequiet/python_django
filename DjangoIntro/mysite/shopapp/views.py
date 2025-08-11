from django.shortcuts import render


def shop(request):
    products = [
        {'name': 'ноутбук', 'price': 75000.50, 'in_stock': True},
        {'name': 'мышь', 'price': 1200.75, 'in_stock': False},
        {'name': 'клавиатура', 'price': 3500.00, 'in_stock': True},
    ]

    context = {
        'products': products,
    }
    return render(request, 'shopapp/shop-index.html', context=context)