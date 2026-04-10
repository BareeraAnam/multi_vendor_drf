from rest_framework import generics
from django.contrib.auth import get_user_model
from core.serializers import RegisterSerializer
from core.models import User
from core.serializers import UserSerializer

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    
    
    
    
#  Admin List
class AdminListView(generics.ListAPIView):
    queryset = User.objects.filter(role='admin')
    serializer_class = UserSerializer


#  Vendor List
class VendorListView(generics.ListAPIView):
    queryset = User.objects.filter(role='vendor')
    serializer_class = UserSerializer


#  Buyer List
class BuyerListView(generics.ListAPIView):
    queryset = User.objects.filter(role='buyer')
    serializer_class = UserSerializer    