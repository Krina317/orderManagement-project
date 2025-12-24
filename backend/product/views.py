from .models import Products
from .serializer import ProductSerializer
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def getProducts(request):
    products = Products.objects.all()
    serializer = ProductSerializer(products,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)