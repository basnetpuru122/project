from django.contrib import admin
from .models import RefundRequest

@admin.register(RefundRequest)
class RefundAdmin(admin.ModelAdmin):
    list_display = ('user', 'order', 'status', 'amount', 'automatic', 'created_at')
    list_filter = ('status', 'automatic')
