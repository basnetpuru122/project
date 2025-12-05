from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from cms.models import CompanyProfile, TeamMember, EmailSettings
from store.models import Category, Product, SKU

class Command(BaseCommand):
    help = 'Initialize demo data: admin, demo user, sample products/categories.'

    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            admin = User(username='admin', email='admin@example.com', is_staff=True, is_superuser=True)
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('Created admin (admin/admin123)'))
        else:
            self.stdout.write('Admin already exists')

        if not User.objects.filter(username='demo').exists():
            demo = User(username='demo', email='demo@example.com', name='Demo User')
            demo.set_password('demo123')
            demo.save()
            self.stdout.write(self.style.SUCCESS('Created demo user (demo/demo123)'))
        else:
            self.stdout.write('Demo user already exists')

        cat, _ = Category.objects.get_or_create(name='General', slug='general')
        p1, _ = Product.objects.get_or_create(name='Sample Product', slug='sample-product', category=cat, price=100)
        SKU.objects.get_or_create(product=p1, sku_code='SP-001', stock=50)

        CompanyProfile.objects.get_or_create(about='About A.P. Enterprises', mission='Our Mission', vision='Our Vision')
        EmailSettings.objects.get_or_create(info_email='info@apmc.com.np')
        TeamMember.objects.get_or_create(name='Member 1', position='Manager', email='member1@apmc.com.np')
        TeamMember.objects.get_or_create(name='Member 2', position='Lead', email='member2@apmc.com.np')
        TeamMember.objects.get_or_create(name='Member 3', position='Coordinator', email='member3@apmc.com.np')
        TeamMember.objects.get_or_create(name='Member 4', position='Support', email='member4@apmc.com.np')

        self.stdout.write(self.style.SUCCESS('Demo data initialized'))
