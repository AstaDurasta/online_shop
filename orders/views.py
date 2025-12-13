from django.shortcuts import render, redirect
from django.views.generic import ListView
from orders.models import Order
from accounts.models import Profile
from datetime import datetime


class CartListView(ListView):
    model = Order
    template_name = 'orders/cart.html'
    context_object_name = 'order_list'

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(user=self.request.user, status=Order.Status.CART)
        self.total = 0
        if queryset:
            for order in queryset:
                self.total += order.product.price
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total'] = self.total
        current_user = self.request.user
        context['name'] = f"{current_user.first_name} {current_user.last_name}"
        profile = Profile.objects.get(user=current_user)
        context['address'] = profile.address
        context['telephone'] = profile.telephone
        # Домашнее задание 1
        birthday = profile.birth_day
        today = datetime.now().date()
        is_birthday = False
        if today.month == birthday.month and today.day == birthday.day:
            is_birthday = True            
            context['total'] = float(self.total) * 0.85
        context['is_birthday'] = is_birthday
        
        return context
    
    def post(self, request, *args, **kwargs):
        current_user = self.request.user
        profile = Profile.objects.get(user=current_user)
        if not current_user.first_name or not current_user.last_name or not profile.telephone or not profile.address:
            return redirect('profile', user_name=current_user.username)
        order_list = Order.objects.all().filter(user=current_user, status=Order.Status.CART)
        for order in order_list:
            product = order.product
            if product.count > 0:
                order.status = Order.Status.CREATED
                order.save()                
                product.count -= 1 
                product.save()
            else:
                order.delete()
        return redirect('delivery')
    

class DeliveryListView(ListView):
    model = Order
    template_name = 'orders/delivery.html'
    context_object_name = 'order_list'

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(user=self.request.user).exclude(status=Order.Status.CART).order_by("-datetime_updated")
        return queryset

def remove_order(request, order_id):
    order = Order.objects.get(id=order_id)
    order.delete()
    return redirect("cart")