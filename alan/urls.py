from django.urls import path
from .views import IndexView, ShopListView, ProductDetailView, about, contact

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('shop/', ShopListView.as_view(), name='shop_list'),
    path('product/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
]