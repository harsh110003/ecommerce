from django.contrib import admin
from .models import Product, Customer, Cart, Payment, OrderPlaced,Wishlist
# from django.contrib.auth.models import Group

# Register your models here.
admin.site.register(Product)
@admin.register(Customer)
class CustomerModelAdmin(admin.ModelAdmin):
    list_display = ['id','user','locality','city','state','zipcode']
admin.site.register(Cart)
admin.site.register(OrderPlaced)
admin.site.register(Payment)

@admin.register(Wishlist)
class WishlistModelAdmin(admin.ModelAdmin):
    list_display = ['id','user','product']

# admin.site.unregister(Group)
