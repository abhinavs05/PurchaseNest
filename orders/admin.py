from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product_name', 'price', 'quantity', 'subtotal']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'full_name', 'status', 'total', 'payment_method', 'created_at']
    list_filter = ['status', 'payment_method', 'payment_status']
    list_editable = ['status']
    readonly_fields = ['created_at', 'updated_at', 'subtotal', 'shipping_cost', 'total']
    search_fields = ['user__username', 'full_name', 'email']
    inlines = [OrderItemInline]
