from django.shortcuts import render,redirect
from Adminapp.models import *
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login

# Create your views here.

def excercise(request):
    return render(request,'excercise.html')

def dashboard(request):
    category = CategoryDb.objects.all()
    product = ProductDb.objects.all()
    return render(request,'dashboard.html',{'category':category,'product':product})

def add_category(request):
    return render(request,'add_category.html')

def save_category(request):
    if request.method == "POST":
        a = request.POST.get('Category_name')
        h = request.POST.get('Description')
        img = request.FILES['Cimage']

        obj = CategoryDb(Category_name=a,Description=h,image=img)
        obj.save()
        return redirect(add_category)

def display_category(request):
    data = CategoryDb.objects.all()
    return render(request,'display_category.html',{'data':data})

def edit_category(request,category_id):
    category = CategoryDb.objects.get(id = category_id)
    return render(request,'edit_category.html',{'category':category})

def update_category(request,category_id):
    if request.method == "POST":
        a = request.POST.get('Category_name')
        h = request.POST.get('Description')

        try:
            img = request.FILES['Cimage']
            fs = FileSystemStorage()
            file = fs.save(img.name,img)

        except MultiValueDictKeyError:
            file = CategoryDb.objects.get(id = category_id).image

        CategoryDb.objects.filter(id=category_id).update(Category_name=a,Description=h,image=file)
        return redirect(display_category)


def delete_category(request,category_id):
    category = CategoryDb.objects.filter(id=category_id)
    category.delete()
    return redirect(display_category)

# **************************************************************************************************************

def add_product(request):
    category = CategoryDb.objects.all()
    return render(request,'add_product.html',{'category':category})

def save_product(request):
    if request.method == "POST":
        a =request.POST.get('Category_name')
        b=request.POST.get('Product_Name')
        c=request.POST.get('Price')
        d=request.POST.get('Short_Description')
        e=request.POST.get('specifications')
        f=request.POST.get('Brand')
        img1 = request.FILES['image1']
        img2 = request.FILES['image2']
        img3 = request.FILES['image3']
        obj = ProductDb(Category_Name=a,Product_Name=b,Price=c,Short_Description=d,Specifications=e,Brand=f,image1=img1,image2=img2,image3=img3)
        obj.save()
        return redirect(add_product)

def display_product(request):
    data = ProductDb.objects.all()
    return render(request,'display_product.html',{'data':data})


def edit_product(request,product_id):
    category = CategoryDb.objects.all()
    product = ProductDb.objects.get(id=product_id)
    return render(request,'edit_product.html',{'product':product,'category':category})

def update_product(request,product_id):
    if request.method == "POST":
        a = request.POST.get('Category_name')
        b = request.POST.get('Product_Name')
        c = request.POST.get('Price')
        d = request.POST.get('Short_Description')
        e = request.POST.get('specifications')
        f = request.POST.get('Brand')

        try:
            img1 = request.FILES['image1']
            fs = FileSystemStorage()
            file1 = fs.save(img1.name,img1)

        except  MultiValueDictKeyError:
            file1 = ProductDb.objects.get(id=product_id).image1

        try:
            img2 = request.FILES["image2"]
            fs = FileSystemStorage()
            file2 = fs.save(img2.name,img2)

        except MultiValueDictKeyError:
            file2 = ProductDb.objects.get(id=product_id).image2

        try:
            img3 = request.FILES["image3"]
            fs = FileSystemStorage()
            file3 = fs.save(img3.name,img3)

        except MultiValueDictKeyError:
            file3 = ProductDb.objects.get(id=product_id).image3

        ProductDb.objects.filter(id=product_id).update(Category_Name=a,Product_Name=b,Price=c,Short_Description=d,
                                                       Specifications=e,Brand=f,image1=file1,image2=file2,
                                                       image3=file3)
        return redirect(display_product)


def delete_product(request,product_id):
    product = ProductDb.objects.filter(id=product_id)
    product.delete()
    return redirect(display_product)


def admin_login(request):
    return render(request,'admin_login.html')

def login_page(request):
    if request.method == "POST":
        uname = request.POST.get('username')
        pswd = request.POST.get('password')
        if User.objects.filter(username__contains=uname).exists():
            data = authenticate(username=uname,password=pswd)
            if data is not None:
                login(request,data)
                request.session['username'] = uname
                request.session['password'] = pswd
                return redirect(dashboard)
            else:
                return redirect(admin_login)
        else:
            return redirect(admin_login)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login)


