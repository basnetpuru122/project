from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('import-export/', views.import_export, name='import_export'),
    path('supplies-services/', views.supplies_services, name='supplies_services'),
    path('contact/', views.contact, name='contact'),
    path('team/', views.team, name='team'),

    path('accounts/', include('accounts.urls')),
    path('store/', include('store.urls')),
    path('', include('orders.urls')),
]
