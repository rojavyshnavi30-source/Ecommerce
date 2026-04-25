from django.urls import path
from .import views
from .models import ecommerce
urlpatterns=[
     path('',views.show_all,name='show_all'),
     path('products/<int:pk>',views.prod_details,name='product'),
     path('addproduct/', views.add_product, name='add_product'),
     path('update/<int:pk>/',views.update_doctor,name='update'),
    path('delete/<int:pk>/',views.delete_doctor,name='delete'),
    path('product_list/', views.product_list, name='product_list'),
    path('product-details-json/<int:id>/', views.product_details_json, name='product_details_json'),
    path('EditProduct/<int:pk>/', views.edit_product, name='edit_product'),
    path('productDelete/<int:id>/', views.product_delete, name='delete_product'),
    path('add_products/', views.add_products, name='add_products'),
    path('search/',views.searchBar,name='search'),

]