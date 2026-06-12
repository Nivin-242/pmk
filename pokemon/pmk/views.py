from django.shortcuts import render,redirect
from . models import products,register,Order,OrderItem,Cart,Wishlist
from .forms import Registerform,Loginform
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt

from io import BytesIO
import base64


# Create your views here.
def home(request):
    return render(request,'home.html')
def users(request):
    return render(request,'users.html')
def about(request):
    return render(request,'about.html')
def explore(request):
    return render(request,'explore.html')
def contact(request):
    return render(request,'contact.html')


def additems(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        details=request.POST.get('details')
        price=request.POST.get('price')
        added=request.POST.get('added')
        image=request.FILES.get('image')

        products.objects.create(name=name,details=details, price= price,added=added,image=image)
        return redirect('home')
    return render(request,'additems.html')
def viewitems(request):

    search = request.GET.get('search')

    if search:
        product = products.objects.filter(name__icontains=search)
    else:
        product = products.objects.all()

    return render(request, 'viewitems.html', {'product': product})
def signup(request):
    if request.method == 'POST':
        form=Registerform(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.username=form.cleaned_data.get("email","")
            user.set_password(form.cleaned_data["password"])
            user.save()
        

        
        return redirect('home')
    else:
        form=Registerform()
    return render(request,'signup.html',{'form':form})
    
def viewuser(request):
    users=register.objects.all()
    return render(request,'users.html',{'data':users})   
def signin(request):
    if request.method == "POST":
        form=Loginform(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = authenticate(request,username=email,password=password)
            if user is not None:
                login(request,user)
                return redirect('home')
            else:
                form.add_error(None,"Invalid email or password.")
        else:
            form=Loginform()
    else:
        form = Loginform()
    return render(request,'signin.html',{"form":form}) 
def signout(request):
    logout(request)
    return redirect('home')
def viewusers(request):
    users= register.objects.filter(is_superuser=False)
    return render(request,'viewusers.html',{"users":users})
@login_required
def editproduct(request, id):

    if not request.user.is_superuser:
        return redirect('home')

    product = products.objects.get(id=id)

    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.details = request.POST.get('details')
        product.price = request.POST.get('price')
        product.added = request.POST.get('added')

        if request.FILES.get('image'):
            product.image = request.FILES.get('image')

        product.save()

        return redirect('viewitems')

    return render(request, 'editproduct.html', {'product': product})
@login_required
def deleteproduct(request, id):

    if not request.user.is_superuser:
        return redirect('home')

    product = get_object_or_404(products, id=id)

    product.delete()

    return redirect('viewitems')
@login_required
def dashboard(request):

    if not request.user.is_superuser:
        return redirect('home')

    total_products = products.objects.count()

    total_users = register.objects.filter(is_superuser=False).count()

    latest_product = products.objects.order_by('-id').first()

    context = {
        'total_products': total_products,
        'total_users': total_users,
        'latest_product': latest_product,
    }

    return render(request, 'dashboard.html', context)
def productdetail(request, id):

    product = get_object_or_404(products, id=id)

    return render(
        request,
        'productdetail.html',
        {'product': product}
    )

    
# =========================
# 🛒 CART FUNCTIONALITY
# =========================

#def add_to_cart(request, product_id):
    product = get_object_or_404(products, id=product_id)

    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid]['quantity'] += 1
    else:
        cart[pid] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1
        }

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('viewitems')


#def view_cart(request):
    cart = request.session.get('cart', {})
    total = 0

    for item in cart.values():
        total += item['price'] * item['quantity']

    return render(request, 'cart.html', {
        'cart': cart,
        'total': total
    })


#def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('view_cart')


# =========================
# ❤️ WISHLIST FUNCTIONALITY
# =========================

#def add_to_wishlist(request, product_id):
    product = get_object_or_404(products, id=product_id)

    wishlist = request.session.get('wishlist', {})
    pid = str(product_id)

    if pid not in wishlist:
        wishlist[pid] = {
            'name': product.name,
            'price': float(product.price)
        }

    request.session['wishlist'] = wishlist
    request.session.modified = True

    return redirect('viewitems')


#def view_wishlist(request):
    wishlist = request.session.get('wishlist', {})

    return render(request, 'wishlist.html', {
        'wishlist': wishlist
    })


#def remove_from_wishlist(request, product_id):
    wishlist = request.session.get('wishlist', {})
    pid = str(product_id)

    if pid in wishlist:
        del wishlist[pid]

    request.session['wishlist'] = wishlist
    request.session.modified = True

    return redirect('view_wishlist')

#def checkout(request):

    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart')

    total = 0

    for item in cart.values():
        total += float(item['price']) * item['quantity']

    order = Order.objects.create(
        user=request.user,
        total_amount=total
    )

    for product_id, item in cart.items():

        product = products.objects.get(id=product_id)

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=item['quantity']
        )

    request.session['cart'] = {}

    return redirect('my_orders')

def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders.html',
        {'orders': orders}
    )
@login_required
#def view_orders(request):

#    if not request.user.is_staff:
#        return redirect('home')

#    orders = Order.objects.all().order_by('-created_at')

#    return render(
#        request,
#        'view_orders.html',
 #       {'orders': orders}
 #   )
def view_orders(request):

    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('home')

    orders = Order.objects.all().order_by('-created_at')

    return render(
        request,
        'view_orders.html',
        {
            'orders': orders
        }
    )

#.........................................
def add_to_cart(request, product_id):

    product = get_object_or_404(products, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('viewitems')
def view_cart(request):

    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(
        request,
        'cart.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )
def remove_from_cart(request, product_id):

    Cart.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    return redirect('view_cart')
def add_to_wishlist(request, product_id):

    product = get_object_or_404(products, id=product_id)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect('viewitems')
def view_wishlist(request):

    wishlist_items = Wishlist.objects.filter(
        user=request.user
    )

    return render(
        request,
        'wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )
def remove_from_wishlist(request, product_id):

    Wishlist.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    return redirect('view_wishlist')
def checkout(request):

    cart_items = Cart.objects.filter(
        user=request.user
    )

    if not cart_items.exists():
        return redirect('view_cart')

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    order = Order.objects.create(
        user=request.user,
        total_amount=total
    )

    for item in cart_items:

        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )

    cart_items.delete()

    return redirect('my_orders')

def sales_dashboard(request):

    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('home')

    # -------------------------
    # PRODUCT SALES GRAPH
    # -------------------------

    sales_data = {}

    items = OrderItem.objects.all()

    for item in items:

        name = item.product.name

        if name not in sales_data:
            sales_data[name] = 0

        sales_data[name] += item.quantity

    # Sort highest selling first
    sorted_products = sorted(
        sales_data.items(),
        key=lambda x: x[1],
        reverse=True
    )

    product_names = [p[0] for p in sorted_products]
    quantities = [p[1] for p in sorted_products]

    plt.style.use('seaborn-v0_8')

    plt.figure(figsize=(12,6))

    bars = plt.bar(
        product_names,
        quantities,
        color='#ffcb05',
        edgecolor='#2a75bb',
        linewidth=2
    )

    plt.title(
        "🏆 Top Selling Pokémon Products",
        fontsize=18,
        fontweight='bold'
    )

    plt.xlabel(
        "Products",
        fontsize=12,
        fontweight='bold'
    )

    plt.ylabel(
        "Units Sold",
        fontsize=12,
        fontweight='bold'
    )

    plt.xticks(
        rotation=30,
        ha='right',
        fontsize=8
    )

    plt.grid(
        axis='y',
        linestyle='--',
        alpha=0.5
    )

    # Show values above bars
    for bar in bars:

        height = bar.get_height()

        plt.text(
            bar.get_x() + bar.get_width()/2,
            height + 0.05,
            str(int(height)),
            ha='center',
            fontweight='bold'
        )

    buffer = BytesIO()

    plt.tight_layout()
    plt.savefig(buffer, format='png')
    buffer.seek(0)

    product_graph = base64.b64encode(
        buffer.getvalue()
    ).decode()

    plt.close()

    # -------------------------
    # SALES TREND GRAPH
    # -------------------------

    dates = []
    totals = []

    orders = Order.objects.all().order_by('created_at')

    for order in orders:

        dates.append(
            order.created_at.strftime("%d-%m")
        )

        totals.append(
            float(order.total_amount)
        )

    plt.style.use('seaborn-v0_8')

    plt.figure(figsize=(12,6))

    plt.plot(
        dates,
        totals,
        marker='o',
        linewidth=3,
        color='#2a75bb'
    )

    plt.fill_between(
        dates,
        totals,
        alpha=0.3,
        color='#ffcb05'
    )

    plt.title(
        "📈 Overall Sales Trend",
        fontsize=18,
        fontweight='bold'
    )

    plt.xlabel(
        "Date",
        fontsize=12,
        fontweight='bold'
    )

    plt.ylabel(
        "Revenue (₹)",
        fontsize=12,
        fontweight='bold'
    )

    plt.grid(
        linestyle='--',
        alpha=0.5
    )

    plt.xticks(rotation=30)

    buffer = BytesIO()

    plt.tight_layout()
    plt.savefig(buffer, format='png')
    buffer.seek(0)

    sales_graph = base64.b64encode(
        buffer.getvalue()
    ).decode()

    plt.close()

    # -------------------------
    # STATS
    # -------------------------

    total_orders = Order.objects.count()

    total_revenue = sum(
        order.total_amount
        for order in Order.objects.all()
    )

    total_products_sold = sum(
        item.quantity
        for item in OrderItem.objects.all()
    )

    context = {
        'product_graph': product_graph,
        'sales_graph': sales_graph,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'total_products_sold': total_products_sold,
    }

    return render(
        request,
        'sales_dashboard.html',
        context
    )

    

def home(request):

    featured_products = products.objects.all()[:4]

    return render(
        request,
        "home.html",
        {
            "featured_products": featured_products
        }
    )