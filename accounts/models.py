from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    # max_digits'ni 12 qildik (milliarder bo'lib ketsa ham sig'ishi uchun) va standart qiymatni 500,000 UZS qildik
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=50000000.00,
                                  verbose_name="Hamyon balansi (UZS)")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Doimiy manzil")

    def __str__(self):
        return f"{self.user.username} profili"


# Har safar yangi User ro'yxatdan o'tganda unga avtomatik ravishda Profile (Hamyon) yaratib beruvchi kod (Signals):
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    # Bu yerda xatolik bermasligi uchun profile borligini tekshirib olgan yaxshi
    if hasattr(instance, 'profile'):
        instance.profile.save()

class Blog(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    content = models.TextField(verbose_name="Maqola matni")
    image = models.ImageField(upload_to='blog_images/', verbose_name="Rasm", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 2026-yilda sanani chiroyli ko'rsatish uchun foydalanamiz

    class Meta:
        verbose_name = "Blog Maqolasi"
        verbose_name_plural = "Blog Maqolalari"
        ordering = ['-created_at'] # Yangi qo'shilganlari tepada turadi

    def __str__(self):
        return self.title