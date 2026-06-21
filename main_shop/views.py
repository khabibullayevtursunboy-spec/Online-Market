from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product, Category, Wishlist, Brand
from .models import SiteSettings, MainBanner, SidePromo
from django.contrib import messages
from accounts.models import Blog

@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    # get_or_create loyihaga kirgan user uchun laykni tekshiradi.
    Wishlist.objects.get_or_create(user=request.user, product=product)
    return redirect(request.META.get('HTTP_REFERER', '/'))


def index_view(request):
    kategoriyalar = Category.objects.all()
    sozlamalar = SiteSettings.objects.first()
    katta_banner = MainBanner.objects.first()
    yon_aksiyalar = SidePromo.objects.all()[:2]
    mahsulotlar = Product.objects.all()
    brendlar = Brand.objects.all()
    blogs = Blog.objects.all()[:3]

    # === MUAMMONING YECHIMI ===
    # Katta bannerga biriktirilgan mahsulotni aniqlaymiz.
    # Agar MainBanner modelingizda product maydoni bo'lsa, o'shani oladi.
    # Agar yo'q bo'lsa, bazadagi eng birinchi mahsulotni banner mahsuloti qilib belgilaydi.
    banner_product = None
    if katta_banner and hasattr(katta_banner, 'product') and katta_banner.product:
        banner_product = katta_banner.product
    else:
        banner_product = Product.objects.first()

    context = {
        'categories': kategoriyalar,
        'settings': sozlamalar,
        'main_banner': katta_banner,
        'promos': yon_aksiyalar,
        'products': mahsulotlar,
        'brands': brendlar,
        'blogs': blogs,
        'banner_product': banner_product, # HTML-dagi 180-qator endi buni taniydi!
    }
    return render(request, 'index.html', context)


def search_view(request):
    kalit_soz = request.GET.get('q', '')
    natijalar = Product.objects.filter(name__icontains=kalit_soz)
    kategoriyalar = Category.objects.all()

    context = {
        'query': kalit_soz,
        'products': natijalar,
        'categories': kategoriyalar,
    }
    return render(request, 'search_results.html', context)


def category_detail_view(request, slug):
    kategoriya = get_object_or_404(Category, slug=slug)
    mahsulotlar = Product.objects.filter(category=kategoriya)
    barcha_kategoriyalar = Category.objects.all()
    sozlamalar = SiteSettings.objects.first()

    context = {
        'category': kategoriya,
        'products': mahsulotlar,
        'categories': barcha_kategoriyalar,
        'settings': sozlamalar,
    }
    return render(request, 'category_detail.html', context)


@login_required
def checkout_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    user_profile = request.user.profile

    if request.method == 'POST':
        if user_profile.balance >= product.price:
            user_profile.balance -= product.price
            user_profile.save()
            messages.success(request, f"🎉 {product.name} muvaffaqiyatli sotib olindi! Balansingizdan {int(product.price)} UZS ayirildi.")
            return redirect('index')
        else:
            messages.error(request, f"❌ Mablag' yetarli emas! Narxi: {int(product.price)} UZS. Balansingiz: {int(user_profile.balance)} UZS.")
            return redirect('index')

    context = {
        'product': product,
    }
    return render(request, 'checkout.html', context)


def success_view(request):
    product_name = request.session.get('last_purchased_product', 'Mahsulot')
    balance = request.session.get('wallet_balance', 0)

    context = {
        'product_name': product_name,
        'balance': round(balance, 2)
    }
    return render(request, 'success.html', context)


def all_brands(request):
    brands = Brand.objects.all()
    return render(request, 'all_brands.html', {'brands': brands})