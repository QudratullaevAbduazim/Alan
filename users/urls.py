from django.urls import path
from .views import RegisterView, LoginView, LogoutView, add_to_cart, cart_view, clear_cart, remove_cart_item

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('cart/', cart_view, name='cart'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', remove_cart_item, name='remove_cart_item'),
    path('cart/clear/', clear_cart, name='clear_cart'),
]
