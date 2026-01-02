from django.urls import path
from .views import index, about, cart, checkout, contact, gallery, my_account, shop, shop_detail, wishlist, detail
urlpatterns=[
    path('', index, name='index'),
    path('about', about, name='about'),
    path('cart', cart, name='cart'),
    path('checkout', checkout, name='checkout'),
    path('contact', contact, name='contact'),
    path('gallery', gallery, name='gallery'),
    path('my_account', my_account, name='my_account'),
    path('shop', shop, name='shop'),
    path('shop_detail', shop_detail, name='shop_detail'),
    path('wishlist', wishlist, name='wishlist'),
    path('detail/<int:id>/', detail, name='detail')
]