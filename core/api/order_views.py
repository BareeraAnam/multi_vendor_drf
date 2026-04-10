from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
from django.db import transaction
from core.serializers import OrderSerializer
from core.models import Cart, Order, OrderItem, Payment

from core.tasks import send_order_email



    # Checkout
class CheckoutView(APIView):

    def post(self, request):

        user = request.user

        cart = Cart.objects.get(user=user)
        cart_items = cart.items.all()

        if not cart_items:
            return Response({"message": "Cart is empty"}, status=400)

        total_price = 0

        with transaction.atomic():

            order = Order.objects.create(
                user=user,
                total_price=0,
                status='pending'
            )

            for item in cart_items:
                total_price += item.product.price * item.quantity

                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )

                item.product.stock -= item.quantity
                item.product.save()

            order.total_price = total_price
            order.save()

            cart.items.all().delete()

            Payment.objects.create(order=order)
        send_order_email.delay(user.email)
        return Response({
            "message": "Order created successfully",
            "order_id": order.id,
            "total": total_price
        }, status=201)
        
        
        #  Order List
class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)
    
#    Order Detail
class OrderDetailView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    lookup_field = 'id'   
    
    