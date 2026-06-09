from django.shortcuts import render,redirect
from . models import products,register
from .forms import Registerform,Loginform
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

# Create your views here.
def home(request):
    return render(request,'home.html')
def list(request):
    return render(request,'list.html')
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

def add_to_cart(request, product_id):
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


def view_cart(request):
    cart = request.session.get('cart', {})
    total = 0

    for item in cart.values():
        total += item['price'] * item['quantity']

    return render(request, 'cart.html', {
        'cart': cart,
        'total': total
    })


def remove_from_cart(request, product_id):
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

def add_to_wishlist(request, product_id):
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


def view_wishlist(request):
    wishlist = request.session.get('wishlist', {})

    return render(request, 'wishlist.html', {
        'wishlist': wishlist
    })


def remove_from_wishlist(request, product_id):
    wishlist = request.session.get('wishlist', {})
    pid = str(product_id)

    if pid in wishlist:
        del wishlist[pid]

    request.session['wishlist'] = wishlist
    request.session.modified = True

    return redirect('view_wishlist')



