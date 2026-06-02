from django.urls import path

from . import views

 

urlpatterns = [

   path('',views.home,name="home"),

   path('products/', views.product_list, name="product_list"),

   path('product/<int:id>/', views.product_detail, name="product_detail"),

   path('category/<int:category_id>/', views.products_by_category, name="products_by_category"),

   path('active-products/', views.active_products, name="active_products"),

   path('price-order/', views.products_by_price, name="products_by_price"),

   path('product-count/', views.product_count, name="product_count"),



]