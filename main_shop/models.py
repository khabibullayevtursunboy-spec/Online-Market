from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class SiteSettings(models.Model):
    phone_number = models.CharField(max_length=50, verbose_name="Telefon raqam")

    class Meta:
        verbose_name = "Sayt sozlamasi"
        verbose_name_plural = "Sayt sozlamalari"

    def __str__(self):
        return "Asosiy sayt sozlamalari"

class MainBanner(models.Model):
    title = models.CharField(max_length=255, verbose_name="Katta sarlavha")
    subtitle = models.CharField(max_length=255, verbose_name="Kichik sarlavha (ustki)")
    description = models.TextField(verbose_name="Kisqa ta'rif", blank=True, null=True)
    image = models.ImageField(upload_to='banners/', verbose_name="Banner rasmi")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='banners')
    class Meta:
        verbose_name = "Asosiy Katta Banner"
        verbose_name_plural = "Asosiy Katta Bannerlar"

    def __str__(self):
        return self.title

class SidePromo(models.Model):
    discount_text = models.CharField(max_length=50, verbose_name="Chegirma matni (Masalan: 20% Off)")
    title = models.CharField(max_length=100, verbose_name="Kategoriya/Sarlavha")
    image = models.ImageField(upload_to='promos/', verbose_name="Kichik rasm", blank=True, null=True)
    link = models.CharField(max_length=500, verbose_name="O'tish havolasi (URL)", default="#")
    bg_color = models.CharField(max_length=20, verbose_name="Fon rangi (Hex yoki Bootstrap klassi)", default="bg-light")

    class Meta:
        verbose_name = "Yon tomondagi aksiya"
        verbose_name_plural = "Yon tomondagi aksiyalar"

    def __str__(self):
        return self.title



