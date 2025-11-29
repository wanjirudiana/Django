from django.shortcuts import render # pyright: ignore[reportMissingModuleSource]

# Create your views here.

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def products(request):
    return render(request, 'products.html')

def contacts(request):
    return render(request, 'contacts.html')