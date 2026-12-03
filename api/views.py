from rest_framework import generics
from django.db import connection
from django.http import JsonResponse
from .models import Product
from .serializers import ProductSerializer


class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


def health_check(request):
    try:
        connection.ensure_connection()
        return JsonResponse({
            "status": "healthy",
            "database": "connected"
        })
    except Exception as error:
        return JsonResponse({
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(error)
        }, status=503)