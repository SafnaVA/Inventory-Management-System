from django.shortcuts import render,redirect
from . models import *

# Create your views here.
def get_started(request):
    return render(request, 'getstart.html')
def home(request):
    return render(request,'home.html')
def add(request):
    if request.method=="POST":
        add_obj=Add()
        add_obj.name=request.POST.get('name')
        add_obj.price=request.POST.get('price')
        add_obj.quantity=request.POST.get('quantity')
        add_obj.save()
    return render(request,'Addproduct.html')


def sale(request):
    products = Add.objects.all()
    message = ""

    if request.method == "POST":
        product_id = request.POST.get("product")
        qty_sold = int(request.POST.get("quantity"))

        product = Add.objects.get(product_id=product_id)

        if product.quantity >= qty_sold:
            product.quantity -= qty_sold
            product.save()
            message = f" Sale recorded! {qty_sold} {product.name}(s) sold."
        else:
            message = f" Not enough stock! Only {product.quantity} left."

    return render(request, "salerecord.html", {"products": products, "message": message})

def view_products(request):
    products = Add.objects.all()
    return render(request, 'view_product.html', {'products': products})

def purchase(request):
    products = Add.objects.all()
    message = ""

    if request.method == "POST":
        product_id = request.POST.get("product")
        qty_purchased = int(request.POST.get("quantity"))

        #  Get product by its primary key field
        product = Add.objects.get(product_id=product_id)

        # Increase the stock count
        product.quantity += qty_purchased
        product.save()

        message = f" Purchase recorded! Added {qty_purchased} to {product.name} stock."


    return render(request, "purchaserecord.html", {"products": products, "message": message})
def report(request):
    products = Add.objects.all()
    total_products = products.count()
    total_stock = sum(p.quantity for p in products)
    total_value = sum(p.price * p.quantity for p in products)

    return render(request, "report.html", {
        "products": products,
        "total_products": total_products,
        "total_stock": total_stock,
        "total_value": total_value,
    })
def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == "safna" and password == "safna@123":
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password ❌'})

    return render(request, 'login.html')

