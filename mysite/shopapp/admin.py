from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest

from .models import Product, Order, ProductImage


class OrderInline(admin.TabularInline):
    model = Product.orders.through

class ProductInline(admin.StackedInline):
    model = ProductImage

@admin.action(description="Архивировать запись")
def mark_archived(modeladmin: admin.ModelAdmin, request: HttpRequest,
                  queryset: QuerySet):
    queryset.update(archived=True)

@admin.action(description="Разархивировать запись")
def unmark_archived(modeladmin: admin.ModelAdmin, request: HttpRequest,
                  queryset: QuerySet):
    queryset.update(archived=False)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    actions = [
        mark_archived,
        unmark_archived,
               ]
    inlines = [
        OrderInline,
        ProductInline,
    ]
    list_display = ("pk", "name", "price", "description_short", "discount",
                    "archived")
    list_display_links = "pk", "name"
    search_fields = "price", "name"
    fieldsets = [
        (None, {
            "fields": ("name", "description")
        }),
        ("Меню цены", {
            "fields": ("price", "discount")
        }),
        ("Архивация", {
            "fields": ("archived",),
            "classes": ("collapse",),
            "description": "Доп. опция. Архивирует запись"
        }),
        ("Изображения", {
            "fields": ("preview", )
        }),
    ]

    def description_short(self, obj: Product) -> str:
        if len(obj.description) < 48:
            return obj.description
        return obj.description[:48] + "..."


class ProductInline(admin.TabularInline):
    model = Order.products.through


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [
        ProductInline,
    ]
    list_display = "delivery_address", "promocode", "created_at", "user_verbose"

    def get_queryset(self, request):
        return Order.objects.select_related("user").prefetch_related("products")

    def user_verbose(self, obj: Order) -> str:
        return obj.user.first_name or obj.user.username
