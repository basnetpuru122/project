from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from orders.models import Order, OrderItem
from .models import RefundRequest

@login_required
def request_refund(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if request.method == 'POST':
        reason = request.POST.get('reason', '')
        amount = request.POST.get('amount', order.total_amount)
        RefundRequest.objects.create(user=request.user, order=order, reason=reason, amount=amount)
        messages.success(request, 'Refund requested')
        return redirect('order_tracking', order_id=order.id)
    return render(request, 'refunds/request_refund.html', {'order': order})

@login_required
def refund_history(request):
    refunds = RefundRequest.objects.filter(user=request.user)
    return render(request, 'refunds/refund_history.html', {'refunds': refunds})
