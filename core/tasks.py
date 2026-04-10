from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_order_email(user_email):
    send_mail(
        'Order Placed',
        'Your order has been placed successfully!',
        'breeraanam4@gmail.com',
        [user_email],
        fail_silently=False,
    )