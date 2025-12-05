from django.db import models


class CompanyProfile(models.Model):
    about = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)


class TeamMember(models.Model):
    name = models.CharField(max_length=120)
    position = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    profile_photo = models.ImageField(upload_to='team/', blank=True)


class SliderBanner(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='banners/')
    link = models.URLField(blank=True)


class SocialLink(models.Model):
    platform = models.CharField(max_length=80)
    url = models.URLField()


class Location(models.Model):
    map_iframe = models.TextField(help_text='Google Maps iframe HTML')


class SiteSettings(models.Model):
    website_name = models.CharField(max_length=200, default='A.P. Enterprises')
    logo = models.ImageField(upload_to='site/', blank=True)
    favicon = models.ImageField(upload_to='site/', blank=True)


class EmailSettings(models.Model):
    info_email = models.EmailField(blank=True)
