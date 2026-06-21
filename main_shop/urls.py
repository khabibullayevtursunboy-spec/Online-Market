from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('search/', views.search_view, name='search'),
    path('xarid/<int:product_id>/', views.checkout_view, name='checkout'),
    path('buyurtma-tayyor/', views.success_view, name='order_success'), # <-- Shunga e'tibor bering
    path('category/<slug:slug>/', views.category_detail_view, name='category_detail'),
path('wishlist/toggle/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),
path('brands/', views.all_brands, name='all_brands'),]