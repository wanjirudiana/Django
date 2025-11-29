from django.urls import path # type: ignore
from myapp import views

#add services, products, contact

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('products/', views.products, name='products'),
    path('contacts/', views.contacts, name='contacts'),
]