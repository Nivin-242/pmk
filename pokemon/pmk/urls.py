from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns=[
    path('',views.home,name='home'),
    path('uers/',views.users,name='users'),
    path('additems/',views.additems,name='additems'),
    path('viewitems/',views.viewitems,name='viewitems'),
    path('signup/',views.signup,name='signup'),
    path('viewuser/',views.viewuser,name='viewuser'),
    path('signout/',views.signout,name='signout'),
    path('signin/',views.signin,name='signin'),
    path('viewusers/',views.viewusers,name='viewusers'),
    path('about/',views.about,name='about'),
    path('explore/',views.explore,name='explore'),
    path('contact/',views.contact,name='contact'),
    path('editproduct/<int:id>/', views.editproduct, name='editproduct'),
    path('deleteproduct/<int:id>/', views.deleteproduct, name='deleteproduct'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('product/<int:id>/',views.productdetail,name='productdetail'),
    path('cart/', views.view_cart, name='view_cart'),
path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

path('wishlist/', views.view_wishlist, name='view_wishlist'),
path('add-to-wishlist/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
path('remove-from-wishlist/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
path('checkout/', views.checkout, name='checkout'),
path('orders/', views.my_orders, name='my_orders'),
path('view-orders/',views.view_orders,name='view_orders'),
path('sales-dashboard/',views.sales_dashboard,name='sales_dashboard'),

]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )