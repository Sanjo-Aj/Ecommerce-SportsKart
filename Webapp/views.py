from django.shortcuts import render,redirect
from Adminapp.models import ProductDb,CategoryDb
from Webapp.models import User_registerDb


# Create your views here.

def home_page(request):
    categories = CategoryDb.objects.all()
    return render(request,'index1.html',{'categories':categories})

def all_products(request):
    products = ProductDb.objects.all()
    return render(request,'all_products1.html',{'products':products})


def all_product(request):
    products = ProductDb.objects.all()
    categories = CategoryDb.objects.all()
    return render(request,'all-products2.html',{'products':products,'categories':categories})

def filtered(request,cat_name):
    products = ProductDb.objects.filter(Category_Name=cat_name)
    return render(request, 'filtered_products.html', {'products': products})

def single_product(request,pro_id):
    product = ProductDb.objects.get(id=pro_id)
    categorys = CategoryDb.objects.all()
    return render(request,'single_product.html',{'product':product,'categorys':categorys})

def login_page(request):
    return render(request,'signin_signup.html')

def save_login(request):
    if request.method == "POST":
        name = request.POST.get('Username')
        b = request.POST.get('Password')
        mail = request.POST.get('Email')
        d = request.POST.get('Conf_pass')

        if User_registerDb.objects.filter(Username=name).exists():
            return redirect(login_page)

        elif User_registerDb.objects.filter(email=mail).exists():
            return redirect(login_page)

        else:
            obj = User_registerDb(Username=name, Password=b, email=mail, Conf_Password=d)
            obj.save()
        return redirect(login_page)

def user_login(request):
    if request.method == "POST":
        usname = request.POST.get('Username')
        password = request.POST.get('Password')

        if User_registerDb.objects.filter(Username=usname,Password=password).exists():
            request.session['Username'] = usname
            request.session['Password'] = password
            return redirect(home_page)
        else:
            return redirect(login_page)
    else:
        return redirect(login_page)


def contact_page(request):
    return render(request,'contact_page.html')

def cart_page(request):
    categories = CategoryDb.objects.all()
    products = ProductDb.objects.all()
    return render(request,'cart.html',{'products':products,'categories':categories})

def checkout_page(request):
    return render(request,'checkout.html')