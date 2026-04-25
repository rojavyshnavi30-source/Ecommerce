from django.contrib import admin
from .models import ecommerce,Category, Sub_Category
from .import models

class ecom_admin(admin.ModelAdmin):

    list_display = ('product_name','product_type','selling_price','discount_value')
    list_filter = ('product_name',)
    search_fields = ('product_name','product_type')
    list_display_links = ('product_name',)
    # list_editable = ('is_active',)
    # ordering = ('full_name',)
    exclude = ('tax_percentage','tax_category','discount_type')

admin.site.register(ecommerce,ecom_admin)
admin.site.register(Category)
admin.site.register(Sub_Category)

# Register your models here.
