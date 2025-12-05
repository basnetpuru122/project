from django.shortcuts import render
from cms.models import SliderBanner, CompanyProfile, TeamMember, Location, SiteSettings
from store.models import Product


def home(request):
    banners = SliderBanner.objects.all()
    products = Product.objects.filter(available=True)[:8]
    return render(request, 'pages/home.html', {'banners': banners, 'products': products})


def about(request):
    profile = CompanyProfile.objects.first()
    return render(request, 'pages/about.html', {'profile': profile})


def import_export(request):
    return render(request, 'pages/import_export.html')


def supplies_services(request):
    return render(request, 'pages/supplies_services.html')


def contact(request):
    loc = Location.objects.first()
    return render(request, 'pages/contact.html', {'location': loc})


def team(request):
    members = TeamMember.objects.all()
    return render(request, 'pages/team.html', {'members': members})
