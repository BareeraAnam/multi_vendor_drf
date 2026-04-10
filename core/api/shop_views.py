from rest_framework import generics
from core.models import Shop
from core.serializers import ShopSerializer


# CREATE SHOP (Vendor only)
class ShopCreateView(generics.CreateAPIView):
    serializer_class = ShopSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


# GET MY SHOP
class MyShopView(generics.RetrieveAPIView):
    serializer_class = ShopSerializer

    def get_object(self):
        return Shop.objects.get(owner=self.request.user)


# ALL SHOPS (for buyers)
class ShopListView(generics.ListAPIView):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer