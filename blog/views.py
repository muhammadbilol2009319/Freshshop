from django.shortcuts import render
from .models import *
# Create your views here.
def index(request):
    title = 'Fresh shop'
    home = Home.objects.all()
    gallery=Gallery.objects.all()
    shop=Shop.objects.all()
    contact=Contact.objects.all()
    malumotlar = {
        'title': title,
        'home': home,
        'gallery': gallery,
        'shop':shop,
        'contact': contact
    }
    return render(request,'index.html', context=malumotlar)
def about(request):
    title = 'about'
    contact=Contact.objects.all()
    malumotlar = {
        'title': title,
        'contact': contact
    }
    return render(request,'about.html', context=malumotlar)
def cart(request):
    title = 'cart'
    contact=Contact.objects.all()
    malumotlar = {
        'title': title,
        'contact': contact
    }
    return render(request,'cart.html', context=malumotlar)
def checkout(request):
    title='checkout'
    contact=Contact.objects.all()
    malumotlar={
        'title': title,
        'contact': contact
    }
    return render(request,'checkout.html', context=malumotlar)
def contact(request):
    title='contact'
    contact=Contact.objects.all()
    malumotlar={
        'title': title,
        'contact': contact
    }
    return render(request,'contact.html', context=malumotlar)
def gallery(request):
    title='gallery'
    gallery = Gallery.objects.all()
    malumotlar={
        'title':title,
        'gallery': gallery
    }
    return render(request,'gallery.html',context=malumotlar)
def my_account(request):
    title='my_account'
    contact=Contact.objects.all()
    malumotlar={
        'title':title,
        'contact': contact
    }
    return render(request,'my_account.html',context=malumotlar)
def shop(request):
    title='shop'
    contact=Contact.objects.all()
    malumotlar={
        'title':title,
        'contact': contact
    }
    return render(request,'shop.html',context=malumotlar)
def shop_detail(request):
    title='shop_detail'
    contact=Contact.objects.all()
    malumotlar={
        'title':title,
        'contact': contact
    }
    return render(request,'shop_detail.html',context=malumotlar)
def wishlist(request):
    title='wishlist'
    contact=Contact.objects.all()
    malumotlar={
        'title':title,
        'contact': contact
    }
    return render(request,'wishlist.html', context=malumotlar)

def detail(request,id):
    title = 'detail'
    shop = Shop.objects.get(id=id)
    return render(request, 'detail.html', context={'title': title, 'sh': shop})





