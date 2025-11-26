from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import User, Product, Basket, Order
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
# Create your views here.

def index(request):
    if not request.user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))
    return render(request, "website/main.html", { "username" : request.user.username.upper(), 
        "products" : Product.objects.all()})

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
            if User.objects.filter(username=username).exists():
                message = 'Username already exists'
            else:
                user = User.objects.create_user(username=username, password=password, email=email)
                login(request, user)
                return HttpResponseRedirect(reverse('products'))
    return render(request, 'website/signup.html', {"message": message})

def logout_view(request):
    logout(request)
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
    return render(request, 'website/login.html', {"message": "Logged Out"})

def products_page(request):
    username = request.user.username
    return render(request, "website/main.html", { "username" : username.upper(), 
    "products" : Product.objects.all()})
    
def product_details(request, product_id):
    message = ""
    product = Product.objects.get(id=product_id)
    num = range(1,6)
    if request.method == 'POST':
        product = Product.objects.get(pk=product_id)
        user = request.user
        amount = int(request.POST.get('amount', 1))
        Basket.objects.create(
            user=user,
            product=product,
            amount=amount
        )
        message = "Addedd Successfully!"
        return render(request, "website/product.html", {"product" : product, "list": num, "message": message})
    return render(request, "website/product.html", {"product" : product, "list": num})

def cart_page(request):
    num = range(1,6)
    total_price = 0

    if request.method == 'POST': 
        type = request.POST.get("type")
        if type == "update":
            order_id = request.POST.get('order_id')
            amount = int(request.POST.get('amount', 1))
            order = Basket.objects.get(id=order_id, user=request.user)
            order.amount = amount
            order.save()
        elif type == "delete":
            order_id = request.POST.get('order_id')
            order = Basket.objects.get(id=order_id, user=request.user)
            order.delete()

    user_orders = Basket.objects.filter(user=request.user)
    for order in user_orders:
        order.item_total = order.amount * order.product.price
        total_price += order.item_total
    return render(request, "website/cart.html", {"orders": user_orders, "total_price": total_price, "list": num})
    
def order_page(request):
    user_orders = Basket.objects.filter(user=request.user)
    total_price = 0
    if request.method == 'POST': 
        user_orders = Basket.objects.filter(user=request.user)
        for order in user_orders :
            Order.objects.create (
                user=request.user,
                product=order.product,
                amount=order.amount )
            order.delete()
        return render(request, "website/order.html", {"message": "Ordered Successfully!"})
    for order in user_orders:
        order.item_total = order.amount * order.product.price
        total_price += order.item_total
    return render(request, "website/order.html", {"orders" : user_orders, "total_price": total_price})