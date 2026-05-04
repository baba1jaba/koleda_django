from django.contrib import admin
from .models import Brand, ScentType, Product, Order, Comment, OrderItem, Cart, CartItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1 

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'status', 'total_price', 'created_at'] 
    list_filter = ['status', 'created_at'] 
    inlines = [OrderItemInline] 

admin.site.register(Brand)
admin.site.register(ScentType)
admin.site.register(Product)
admin.site.register(Comment)
admin.site.register(Cart)
admin.site.register(CartItem)