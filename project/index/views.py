from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from django.contrib import messages

def index(request):
    products = Product.objects.all()
    count = request.session.get('count')
    return render(request,'index.html',{"products":products,"count":count})

def cart(request):
    cart = request.session.get('cart',{})
    products = []
    total = 0
    new_cart = {}
    for key,count in cart.items():
        try:
            product = Product.objects.get(id=key)
            product.quantity = count
            product.price_received = product.price * count
            total += product.price_received
            products.append(product)
            new_cart[key] = count
        except Product.DoesNotExist:
            continue
    request.session['cart'] = new_cart
    request.session['count'] = sum(new_cart.values())
    return render(request,'cart.html',{"products":products,"total":total})

def add_cart(request,id):
    cart = request.session.get('cart',{})
    product = get_object_or_404(Product,id=id)
    if str(id) in cart and cart[str(id)] < product.count:
        cart[str(id)] += 1
    elif str(id) not in cart:
        cart[str(id)] = 1
    else:
        messages.error(request,f'{product.name}-ից կարողեք ավելացնել մինչև {product.count} հատ')
        return redirect('index')
    request.session['cart'],request.session['count'] = cart,sum(cart.values())
    return redirect(f'/#product{id}')

def plus_or_minus(request,id):
    cart = request.session.get('cart',{})
    product = Product.objects.get(id=id)
    if request.method == "POST":
        action = request.POST.get('action')
        if str(id) in cart:
            if action == "plus" and cart[str(id)] < product.count:
                cart[str(id)] += 1

            elif action == "minus":
                cart[str(id)] -= 1
                if cart[str(id)] <= 0:
                    del cart[str(id)]
            else:
                messages.error(request,f'{product.name}-ի քանակը բավարար չէ կրկին ավելացնելու համար')
                return redirect('cart')
        request.session['cart'] = cart
        request.session['count'] = sum(cart.values())
    
    return redirect(f'/cart/#cart-item{id}')

def remove_product(request,id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        del cart[str(id)]
    request.session['cart'] = cart
    request.session['count'] = sum(cart.values())
    if cart:
        first_id = next(iter(cart))
        return redirect(f"/cart/#cart-item{first_id}")
    else:
        return redirect('cart')

def clear_cart(request):
    request.session.clear()
    return redirect('cart')
