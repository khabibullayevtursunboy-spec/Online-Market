from django.contrib import admin
from .models import SiteSettings, MainBanner, SidePromo

# Har bir model faqat bir marta ro'yxatdan o'tishi shart!
admin.site.register(SiteSettings)
admin.site.register(MainBanner)
admin.site.register(SidePromo)