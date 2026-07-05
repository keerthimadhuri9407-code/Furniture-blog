from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import OrderForm
from django.contrib import messages
# Home Page
def home(request):
    return render(request, 'home.html')

# Furniture Page
def furniture(request):
    furniture_list = [
        {
            "name": "Wooden Sofa",
            "price": "₹15000",
            "description": "Comfortable wooden sofa."
        },
        {
            "name": "Dining Table",
            "price": "₹12000",
            "description": "6-seater dining table."
        },
        {
            "name": "Office Chair",
            "price": "₹5000",
            "description": "Adjustable office chair."
        },
        {
            "name": "King Size Bed",
            "price": "₹25000",
            "description": "Wooden king size bed."
        }
    ]

    return render(request, 'furniture.html', {"items": furniture_list})

# About Page
def about(request):
    return render(request, 'about.html')

# Register Page
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")

    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})

# Order Page
@login_required
def order(request):

    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()

            messages.success(request, "Order placed successfully!")

            return redirect("home")

    else:
        form = OrderForm()

    return render(request, "order.html", {"form": form})
