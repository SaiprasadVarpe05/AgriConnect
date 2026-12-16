from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('marketplace/', views.marketplace, name='marketplace'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('crops/', views.crops_view, name='crops'),
    path('crops/update/<int:pk>/', views.update_crop_status, name='update_crop_status'),
    path('crops/delete/<int:pk>/', views.delete_crop, name='delete_crop'),

    path('transactions/', views.transactions_view, name='transactions'),
    path('transactions/delete/<int:pk>/', views.delete_transaction, name='delete_transaction'),

    path('my-listings/', views.my_listings_view, name='my_listings'),
    path('my-listings/toggle/<int:pk>/', views.toggle_listing, name='toggle_listing'),
    path('my-listings/delete/<int:pk>/', views.delete_listing, name='delete_listing'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/delete/', views.delete_account, name='delete_account'),

]
