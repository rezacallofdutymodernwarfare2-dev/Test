from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from products.models import *
import json

# Create your views here.
@csrf_exempt
def create_product(request):

    if request.method == 'POST':

        data = json.loads(request.body)

        product = Product.objects.create(
            name=data['name'],
            description=data['description'],
            price=data['price'],
            stock=data['stock']
        )

        return JsonResponse({
            'message': 'Product created successfully',
            'id': product.id
        }, status=201)

    return JsonResponse({'message': 'POST method required'}, status=405)


def get_products(request):

    products = Product.objects.all()

    data = []

    for product in products:
        data.append({
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'price': product.price,
            'stock': product.stock,
            'created_at': product.created_at
        })

    return JsonResponse(data, safe=False)