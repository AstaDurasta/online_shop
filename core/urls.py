from django.urls import path
from core.views import index

from products.views import ProductListView

urlpatterns = [
    path('', ProductListView.as_view(), name='index'),
]