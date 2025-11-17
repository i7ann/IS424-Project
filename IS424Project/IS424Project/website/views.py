from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import User, Product, Ordered_Product
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
# Create your views here.

def index(request):
    if not request.user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))
    return render(request,"website/main.html", { "username" : request.user.username })

def login_page(request):
    message = ""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user) 
            return HttpResponseRedirect(reverse('products'))
        else:
            message = 'Invalid username or password'
    return render(request, 'website/login.html', {"message": message})

def signup_page(request):
    message = ""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')    
        if not username or not password or not email:
            message = 'Please fill in all fields'
        else:
            users = User.objects.all()
            exists = False
            for user in users:
                if user.username == username:
                    exists = True
                    break 
            if exists:
                message = 'Username already exists'
            else:
                user = User.objects.create_user(username=username, password=password, email=email)
                login(request, user)
                return HttpResponseRedirect(reverse('products'))
    return render(request, 'website/signup.html', {"message": message})

def logout_view(request):
    logout(request)
    return render(request, 'website/login.html', {"message": "Logged Out"})

def products_page(request):
    if request.user.is_authenticated:
        username = request.user.username
        return render(request, "website/main.html", { "username" : username.upper(), 
        "products" : Product.objects.all() })
    else:
        return HttpResponseRedirect(reverse('login'))
    

def product_details(request, product_id):
    product = Product.objects.get(id=product_id)
    num = range(1,6)
    if request.method == 'POST':
            product = Product.objects.get(pk=product_id)
            user = request.user
            amount = int(request.POST.get('amount', 1))
            Ordered_Product.objects.create(
                user=user,
                product=product,
                amount=amount
            )
            return render(request, "website/product.html", {"product" : product, "list": num})
    return render(request, "website/product.html", {"product" : product, "list": num})

def cart_page(request):
    user_orders = Ordered_Product.objects.filter(user=request.user)
    total_price = 0
    for order in user_orders:
        order.item_total = order.amount * order.product.price
        total_price += order.item_total
    if request.user.is_authenticated:
        return render(request, "website/cart.html", {"orders": user_orders, "total_price": total_price})
    else:
        return HttpResponseRedirect(reverse('login'))