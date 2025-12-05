from django.contrib import admin
from .models import CompanyProfile, TeamMember, SliderBanner, SocialLink, Location, SiteSettings, EmailSettings

admin.site.register(CompanyProfile)
admin.site.register(TeamMember)
admin.site.register(SliderBanner)
admin.site.register(SocialLink)
admin.site.register(Location)
admin.site.register(SiteSettings)
admin.site.register(EmailSettings)
