from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer
from .models import Product

@api_view(['GET'])
def home(request):
    api_urls = {
        'List': '/product-list/',
        'Detail View': '/product-view/<int:id>/',
        'Create': '/product-create/',
        'Update': '/product-update/<int:id>/',
        'Delete': '/product-delete/<int:id>/',
    }

    return Response(api_urls)

@api_view(['GET'])
def showall(request):
    p = Product.objects.all()
    s = ProductSerializer(p, many=True)
    return Response(s.data)

# Single Product View
@api_view(['GET'])
def singleprodview(request, pk):
    p = Product.objects.get(id=pk)
    s = ProductSerializer(p, many=False)
    return Response(s.data)

@api_view(['GET', 'POST'])
def Createproduct(request):
    s = ProductSerializer(data=request.data)
    if s.is_valid():
        s.save()
    return Response(s.data)

@api_view(['PUT', 'GET'])
def Updateproduct(request, pk):
    p = Product.objects.get(id=pk)
    s = ProductSerializer(instance=p, data=request.data)
    if s.is_valid():
        s.save()
    return Response(s.data)

@api_view(['GET', 'DELETE'])
def Deleteproduct(request, pk):
    p = Product.objects.get(id=pk)
    p.delete()
    return Response("Successfully deleted product")
