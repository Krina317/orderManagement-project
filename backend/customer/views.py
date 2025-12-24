from .models import Customer
from .serializer import CustomerSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def getCustomers(request):
    customers = Customer.objects.all()
    serializer = CustomerSerializer(customers,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)