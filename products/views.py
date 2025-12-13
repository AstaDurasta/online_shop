from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from products.models import Product
from orders.models import Order
from products.forms import ProductFilterForm
from random import shuffle

class ProductListView(ListView):
    model = Product
    template_name = 'products/catalog.html'
    context_object_name = 'product_list'    

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.exclude(count=0)
        # фильтрация
        filter_category = self.request.GET.get('category')
        filter_color = self.request.GET.get('color')
        filter_size = self.request.GET.get('size')
        if filter_category:
            queryset = queryset.filter(category=filter_category)
        if filter_color:
            queryset = queryset.filter(color=filter_color)
        if filter_size:
            queryset = queryset.filter(size=filter_size)
        # объединение по слагу
        slugs = queryset.values_list('slug', flat=True).distinct()
        product_list = []        
        for slug in slugs:
            products = queryset.filter(slug=slug)
            first_product = products.first()            
            product_list.append(first_product)

        shuffle(product_list)        
        return product_list
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['product_filter_form'] = ProductFilterForm(self.request.GET or None)
        return context
    

class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    context_object_name = 'product' 

    def get_object(self, queryset=None):
        slug = self.kwargs.get('slug')
        products = Product.objects.filter(slug=slug).exclude(count=0)
        first_product = products.first()
        sizes = []
        for product in products:
            sizes.append(product.size)
        first_product.size_variants = sizes
        return first_product
    
    def post(self, request, *args, **kwargs):
        # if not request.user.is_authenticated:
        #     return redirect('login')
        
        current_slug = self.kwargs.get('slug')
        selected_size = request.POST.get("sizes")
        selected_product = Product.objects.get(slug=current_slug, size=selected_size)
        Order.objects.create(user=request.user, product=selected_product, status=Order.Status.CART )
        return redirect('cart')