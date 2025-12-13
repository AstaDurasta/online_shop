from django.contrib import admin
from products.models import Color, Category, Size, Product


admin.site.register(Color)
admin.site.register(Category)
admin.site.register(Size)
admin.site.register(Product)