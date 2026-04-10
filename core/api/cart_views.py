from rest_framework import generics, status
from rest_framework.response import Response
from core.models import Cart, CartItem, Product
from core.serializers import CartSerializer, CartItemSerializer, CartItemCreateSerializer
from rest_framework import generics, status
from rest_framework.response import Response
from core.models import Cart, CartItem, Product
from core.serializers import CartSerializer, CartItemSerializer


# GET CART (view cart items)
class CartDetailView(generics.RetrieveAPIView):
    serializer_class = CartSerializer

    def get_object(self):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart

# GET CART (view cart items)
class CartDetailView(generics.RetrieveAPIView):
    serializer_class = CartSerializer

    def get_object(self):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart


# ADD TO CART
class AddToCartView(generics.CreateAPIView):
    serializer_class =  CartItemCreateSerializer 

    def create(self, request, *args, **kwargs):
        user = request.user
        product_id = request.data.get('product')
        quantity = int(request.data.get('quantity', 1))

        cart, created = Cart.objects.get_or_create(user=user)
        product = Product.objects.get(id=product_id)

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )

        if not created:
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity

        cart_item.save()

        return Response({"message": "Product added to cart"}, status=status.HTTP_201_CREATED)


# REMOVE ITEM FROM CART
class RemoveCartItemView(generics.DestroyAPIView):
    def delete(self, request, *args, **kwargs):
        item_id = request.data.get('item_id')
        CartItem.objects.filter(id=item_id, cart__user=request.user).delete()
        return Response({"message": "Item removed"})
# REMOVE ITEM FROM CART
class RemoveCartItemView(generics.DestroyAPIView):
    def delete(self, request, *args, **kwargs):
        item_id = request.data.get('item_id')
        CartItem.objects.filter(id=item_id, cart__user=request.user).delete()
        return Response({"message": "Item removed"})