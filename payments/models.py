from django.db import models
from orders.models import Order


class Payment(models.Model):
    GATEWAY_CHOICES = [
        ('stripe', 'Stripe'),
        ('paypal', 'PayPal'),
        ('esewa', 'eSewa'),
        ('khalti', 'Khalti'),
        ('imepay', 'IME Pay'),
    ]
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    gateway = models.CharField(max_length=20, choices=GATEWAY_CHOICES)
    transaction_id = models.CharField(max_length=100, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='initiated')
    created_at = models.DateTimeField(auto_now_add=True)


class PaymentSettings(models.Model):
    stripe_secret = models.CharField(max_length=200, blank=True)
    paypal_client_id = models.CharField(max_length=200, blank=True)
    paypal_secret = models.CharField(max_length=200, blank=True)
    esewa_merchant_id = models.CharField(max_length=100, blank=True)
    khalti_public_key = models.CharField(max_length=200, blank=True)
    khalti_secret_key = models.CharField(max_length=200, blank=True)
    imepay_merchant_code = models.CharField(max_length=100, blank=True)
