from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from store.models import Cart
from .models import Order, OrderItem


def get_cart(request):
    if request.user.is_authenticated:
        return Cart.objects.filter(user=request.user).first()
    session_key = request.session.session_key
    return Cart.objects.filter(session_key=session_key).first() if session_key else None


@login_required
def checkout(request):
    cart = get_cart(request)
    if not cart or cart.item_count == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('store:cart')

    shipping = 0 if cart.total >= 999 else 49
    grand_total = cart.total + shipping

    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            payment_method=request.POST.get('payment_method', 'cod'),
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            pincode=request.POST.get('pincode'),
            notes=request.POST.get('notes', ''),
            subtotal=cart.total,
            shipping_cost=shipping,
            total=grand_total,
        )
        for item in cart.items.select_related('product').all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                product_name=item.product.name,
                price=item.product.effective_price,
                quantity=item.quantity,
            )
            if item.product.stock >= item.quantity:
                item.product.stock -= item.quantity
                item.product.save()
        cart.items.all().delete()
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('orders:order_detail', pk=order.id)

    return render(request, 'orders/checkout.html', {
        'cart': cart,
        'shipping': shipping,
        'grand_total': grand_total,
        'user': request.user,
    })


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def cancel_order(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    if order.status in ('pending', 'confirmed'):
        order.status = 'cancelled'
        order.save()
        messages.success(request, f'Order #{order.id} has been cancelled.')
    else:
        messages.error(request, 'This order cannot be cancelled.')
    return redirect('orders:order_detail', pk=pk)
