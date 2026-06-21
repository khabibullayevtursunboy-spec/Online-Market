from .models import CartItem


def cart_context(request):
    if request.user.is_authenticated:
        # Tizimga kirgan foydalanuvchining savatchasidagi barcha mahsulotlar
        cart_items = CartItem.objects.filter(user=request.user)
        # Savatchadagi umumiy narxni hisoblash
        total_price = sum(item.get_total_price() for item in cart_items)
        # Savatchadagi mahsulotlarning umumiy soni
        cart_count = sum(item.quantity for item in cart_items)
    else:
        cart_items = []
        total_price = 0
        cart_count = 0

    return {
        'global_cart_items': cart_items,
        'global_cart_total': total_price,
        'global_cart_count': cart_count,
    }