
from django.urls import path
from core.api.product_views import ProductListCreateView
from core.api.auth_views import RegisterView, AdminListView, VendorListView, BuyerListView
from core.api.cart_views import AddToCartView, CartDetailView, RemoveCartItemView
from core.api.order_views import CheckoutView, OrderListView, OrderDetailView
from core.api.shop_views import ShopCreateView, ShopListView
from core.api.payment_views import CreateStripeSessionView
from rest_framework import generics, permissions
from core.models import Review
from core.serializers import ReviewSerializer

class ReviewCreateView(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('admins/', AdminListView.as_view()),
    path('vendors/', VendorListView.as_view()),
    path('buyers/', BuyerListView.as_view()),
    path('products/', ProductListCreateView.as_view()),
    path('cart/', CartDetailView.as_view()),
    path('cart/add/', AddToCartView.as_view()),
    path('cart/remove/', RemoveCartItemView.as_view()),
    path('checkout/', CheckoutView.as_view()),
    path('orders/', OrderListView.as_view()),
    path('order/<int:id>/', OrderDetailView.as_view()),
    path('shop/create/', ShopCreateView.as_view()),
    path('shops/', ShopListView.as_view()),
    path('create-payment/', CreateStripeSessionView.as_view()),
    path('review/', ReviewCreateView.as_view()),
    
    
]