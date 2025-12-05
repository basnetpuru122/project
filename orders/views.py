from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from store.models import SKU, Product
from .models import Cart, CartItem, Order, OrderItem


def _get_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


@login_required
def cart_view(request):
    cart = _get_cart(request.user)
    items = cart.items.select_related('sku', 'sku__product')
    total = sum([i.total_price for i in items])
    return render(request, 'orders/cart.html', {'items': items, 'total': total})


@login_required
def add_to_cart(request, sku_id):
    sku = get_object_or_404(SKU, id=sku_id)
    cart = _get_cart(request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, sku=sku)
    if not created:
        item.quantity += 1
        item.save()
    messages.success(request, 'Added to cart')
    return redirect('cart')


@login_required
def checkout(request):
    cart = _get_cart(request.user)
    items = cart.items.select_related('sku', 'sku__product')
    total = sum([i.total_price for i in items])
    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            shipping_address=request.POST.get('shipping_address', ''),
        )
        for i in items:
            OrderItem.objects.create(order=order, sku=i.sku, quantity=i.quantity, price=i.unit_price)
        cart.items.all().delete()
        messages.success(request, 'Order placed. Proceed to payment.')
        return redirect('order_tracking', order_id=order.id)
    return render(request, 'orders/checkout.html', {'items': items, 'total': total})


@login_required
def order_tracking(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_tracking.html', {'order': order})
