from django.shortcuts import render
from django.db.models import Sum
from .models import Cart
# Create your views here.


def home(request):
    return render(request, 'home.html')

def shop(request):
    return render(request, 'shop.html')

def cart(request):
    return render(request, 'cart.html')

def cart_page(request):
    cart = Cart.objects.get(user=request.user)

    items = cart.cartitem_set.all()

    # jami mahsulot soni
    count = items.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    return render(request, 'cart.html', {
        'items': items,
        'count': count
    })