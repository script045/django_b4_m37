from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from rest_framework.response import Response
from rest_framework import status

from .serializers import *
from .models import *

from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

# Create your views here.

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)

        serializer = UserSerializerWithToken(self.user).data

        for k, v in serializer.items():
            data[k] = v
            return data
        

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
    

@api_view(['POST'])
@csrf_exempt
def registerUser(request):
    data = request.data 

    try:
        user = User.objects.create(
            first_name = data['name'],
            username = data['email'],
            email = data['email'],
            password = make_password(data['password'])
        )

        serializer = UserSerializerWithToken(user, many=False)
        return Response(serializer.data)
    except:
        message = {'detail': 'User with this email already exists'}
        return Response(message, status=status.HTTP_400_BAD_REQUEST)
    


@api_view(['GET'])
def getProducts(request):
    products = Product.objects.all()
    serilizer = ProductSerializer(products, many=True)
    return Response(serilizer.data)





@api_view(['GET'])
def GetOrders(request):
    """Get all orders"""
    orders = Order.objects.all()
    serializer = Orderserializer(orders, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def GetOrderDetail(request, pk):
    """Get single order by ID"""
    try:
        order = Order.objects.get(id=pk)
        serializer = Orderserializer(order)
        return Response(serializer.data)
    except Order.DoesNotExist:
        return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def GetCustomerOrders(request, pk):
    """Get all orders for a specific customer"""
    try:
        customer = Customer.objects.get(id=pk)
        orders = Order.objects.filter(customer=customer)
        serializer = Orderserializer(orders, many=True)
        return Response(serializer.data)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@csrf_exempt
def CreateOrder(request, pk):
    """Create a new order for a customer"""
    try:
        customer = Customer.objects.get(id=pk)
        data = request.data.copy()
        data['customer'] = customer.id

        serializer = Orderserializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['PUT'])
@csrf_exempt
def UpdateOrder(request, pk):
    """Update an existing order"""
    try:
        order = Order.objects.get(id=pk)
        serializer = Orderserializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Order.DoesNotExist:
        return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
@csrf_exempt
def DeleteOrder(request, pk):
    """Delete an order"""
    try:
        order = Order.objects.get(id=pk)
        order.delete()
        return Response({'message': 'Order deleted successfully'}, status=status.HTTP_200_OK)
    except Order.DoesNotExist:
        return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)