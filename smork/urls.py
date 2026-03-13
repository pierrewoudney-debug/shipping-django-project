from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('packages/', views.package_list, name='package_list'),

    path('add/', views.add_package, name='add_package'),

    path('edit/<int:pk>/', views.edit_package, name='edit_package'),

    path('delete/<int:pk>/', views.delete_package, name='delete_package'),

    path('login/', views.CustomLoginView.as_view(), name='login'),

    path('logout/', views.CustomLogoutView.as_view(), name='logout'),

    path('register/', views.register, name='register'),

    path('dashboard/', views.dashboard, name='dashboard'),
]