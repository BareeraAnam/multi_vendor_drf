import stripe
from django.conf import settings
from rest_framework.response import Response
from rest_framework.views import APIView
from core.models import Order
stripe.api_key = settings.STRIPE_SECRET_KEY


class CreateStripeSessionView(APIView):
    def post(self, request):
        
        order = Order.objects.filter(user=request.user).last()

        if not order:
            return Response({"error": "No order found"}, status=400)

        total = sum(item.product.price * item.quantity for item in order.items.all())

        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': f'Order #{order.id}',
                    },
                    
                    'unit_amount': int(total * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url='http://127.0.0.1:8000/success/',
            cancel_url='http://127.0.0.1:8000/cancel/',
        )

        return Response({'url': session.url})