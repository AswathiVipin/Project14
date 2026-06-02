from django.shortcuts import render

# Create your views here.
from.models import Product


def home(request):
   
   return render(request,"home.html")


def product_list(request):

    products=Product.objects.all()

    return render(request,"product_list.html",{"products":products})


def product_detail(request, id):

   product = Product.objects.get(id=id)

   return render(request, "product_detail.html", {"product": product})


def products_by_category(request, category_id):

   products = Product.objects.filter(category_id=category_id)

   return render(request, "products_by_category.html", {"products": products})


def active_products(request):

   products = Product.objects.exclude(is_active=False)

   return render(request, "active_products.html", {"products": products})



def products_by_price(request):

   products = Product.objects.order_by('-price')

   return render(request, "products_by_price.html", {"products": products})


def product_count(request):

   total = Product.objects.count()

   return render(request, "product_count.html", {"total": total})


