from django.urls import path
from Webapp import views

urlpatterns = [
     path('home_page/',views.home_page,name='home_page'),
     path('all_products',views.all_products,name='all_products'),
     path('all_product',views.all_product,name='all_product'),
     path('single_product/<pro_id>/',views.single_product,name='single_product'),
     path('filtered/<cat_name>/',views.filtered,name='filtered'),
     path('login_page',views.login_page,name='login_page'),
     path('save_login',views.save_login,name='save_login'),
     path('user_login',views.user_login,name='user_login'),
     path('contact_page',views.contact_page,name='contact_page'),
     path('cart_page',views.cart_page,name='cart_page'),
     path('checkout_page',views.checkout_page,name='checkout_page'),

]