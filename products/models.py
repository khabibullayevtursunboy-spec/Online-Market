from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=True)  # agar slug bo'lsa

    # MANA SHU YANGL QATORNI QO'SHING:
    image = models.ImageField(upload_to='category_images/', blank=True, null=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name="Kategoriyasi"
    )
    name = models.CharField(max_length=200, verbose_name="Mahsulot nomi")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi ($)")
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Eski narxi (Skidka uchun)")
    image = models.ImageField(upload_to='products/', verbose_name="Rasmi")
    description = models.TextField(blank=True, null=True, verbose_name="Batafsil ma'lumot")
    is_trending = models.BooleanField(default=False, verbose_name="Trending (Ommabop)")
    is_best_seller = models.BooleanField(default=False, verbose_name="Best Seller (Ko'p sotiladigan)")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan vaqti")

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['-created_at']

    def __str__(self):
        return self.name

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart_items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='Yangi')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"

class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

class Brand(models.Model):
    name = models.CharField(max_length=100, verbose_name="Brend nomi")
    description = models.CharField(max_length=255, blank=True, null=True, verbose_name="Kalta ta'rif (Aksiya matni)")
    image = models.ImageField(upload_to='brands/', verbose_name="Brend rasmi/logotipi")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Brend"
        verbose_name_plural = "Brendlar"

    def __str__(self):
        return self.name

class FeaturedCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    image = models.ImageField(upload_to='categories/', verbose_name="Kategoriya rasmi")

    class Meta:
        verbose_name = "Rasmli Kategoriya"
        verbose_name_plural = "Rasmli Kategoriyalar"

    def __str__(self):
        return self.name