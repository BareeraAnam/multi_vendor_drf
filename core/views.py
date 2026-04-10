from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer


from django.http import HttpResponse
def home(request):
    return HttpResponse("""
        <div style="
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            background-color: #f5f5f5;
        ">
            <h1 style="color: Blue;">
                Multi-Vendor E-Commerce Platform in DRF 
            </h1>
        </div>
    """)
User = get_user_model()

# Register
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

# Product
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    