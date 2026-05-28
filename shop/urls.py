from django.contrib import admin
from django.contrib.auth.views import LoginView
from django.urls import path
from shop import views
urlpatterns = [
    path('logout/', views.logout_user, name='logout'),

    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path(
        'login/',
         LoginView.as_view(
             template_name='shop/login.html',
             next_page='home',
         ),
        name='login'
),
    path(
        'like-product/int:pk>/',
        views.like_product,
        name='like_product'
    ),
    path(
        'profile/',
        views.profile,
        name='profile'
    ),
    path(
        'update-comment/<int:pk>/',
        views.update_comment,
        name='update_comment'
    ),

    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('create-product/', views.create_product, name='create_product'),
    path('update-product/<int:pk>/', views.update_product, name='update_product'),
    path('delete-product/<int:pk>/', views.delete_product, name='delete_product'),
    path('delete-comment/<int:pk>/', views.delete_comment, name='delete_comment'),
    path('create-comment/<int:pk>/', views.create_comment, name='create_comment'),
    path('like-product/<int:pk>/',
         views.like_product,
         name='like_product'),

]