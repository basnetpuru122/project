from django.urls import path
from . import views

urlpatterns = [
    path('request/<int:order_id>/', views.request_refund, name='request_refund'),
    path('history/', views.refund_history, name='refund_history'),
]
