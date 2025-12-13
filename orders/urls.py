from django.urls import path
from orders.views import CartListView, DeliveryListView, remove_order

urlpatterns = [
    path('cart', CartListView.as_view(), name='cart'),
    path('delivery', DeliveryListView.as_view(), name='delivery'),
    path('delete_order/<int:order_id>', remove_order, name='delete_order_from_cart'),
]