from django.shortcuts import render, redirect
from django.contrib.auth.models import auth
from pyexpat.errors import messages
from .models import Category,Subcategory


# Create your views here.
def adminlogin(request):
    return render(request,'login.html')

def dashboard(request):
    return render(request,'dashboard.html')

def showCategories(request):
    obj=Category.objects.all()
    return render(request,'categories.html',{'cat':obj})

def loadCategory(request):
    return render(request,'add_category.html')

def login(request):
    if request.method=='POST': #fetch the value of username(admin) and password
        vuname=request.POST.get('uname')
        vpwd=request.POST.get('pwd')

        #it will compare the value given in the textbox with the table field
        myadmin=auth.authenticate(username=vuname,password=vpwd)

        if myadmin is not None: #check with no empty field/no duplicate /pair
            auth.login(request,myadmin)
            return redirect('/dashboard')
        else:
            messages.success(request,'Invalid Credentials!!')
            return redirect('adminlogin')
    else:
        return render(request,'login.html')


def logout(request):
    auth.logout(request)
    return redirect('/adminLogin')

def insertRecord(request):
    if request.method=='POST':
        vname=request.POST.get('cname') #fetch the value fom textbox
        obj=Category() #created the obj of category class
        obj.category_name=vname #save the value of textbox in the table field name
        obj.save()
        return redirect('/showcategories') #redirects to the form page
    else:
        return render(request,'categories.html')

def getRecordById(request,cid):
    obj=Category.objects.get(id=cid) #to get record by id
    return render(request,'edit_category.html',{'cat':obj})

def updateRecord(request,cid):
    obj = Category.objects.get(id=cid)
    vname = request.POST.get('cname') #fetch the value from the text box
    obj.category_name=vname
    obj.save()
    return redirect('/showcategories')

def deleteRecord(request,cid):
    obj = Category.objects.get(id=cid) #get the record by id
    obj.delete()
    return redirect('/showcategories')

def showsubcategories(request):
    obj=Subcategory.objects.all()
    #obj=Category.objects.all()
    obj=(Category.objects.raw("SELECT * FROM ecommercedb.adminapp_category  LEFT JOIN ecommercedb.adminapp_subcategory ON adminapp_subcategory.id=adminapp_category.id;"))

    return render(request,'subcategories.html',{'subcat':obj})

def add_subcategory(request):
    obj = Category.objects.all()
    return render(request, 'add_subcategories.html',{'cat':obj})

def insertRecord_subcate(request):
    if request.method=='POST':
        vname=request.POST.get('category') #fetch the value fom textbox
        vsubcate=request.POST.get('subcategory_name')
        obj=Category() #created the obj of category class
        obj.category_name=vname #save the value of textbox in the table field name
        obj.subcategory_name=vsubcate #save the list of subcategory
        obj.save()
        return redirect('showsubcategories') #redirects to the form page
    else:
        return render(request,'subcategories.html')


def editRecordById(request,cid):
    cat=Category.objects.all()
    obj=Subcategory.objects.get(id=cid)
    return render(request,'edit_subcategory.html',{'subcat':obj,'cat':cat})

def updateSubCategory(request, subcat_id):
    if request.method == 'POST':
        category_id = request.POST.get('category')
        subcat_name = request.POST.get('subcategory_name')

        subcat = Subcategory.objects.get(id=subcat_id)
        subcat.subcategory_name = subcat_name
        subcat.category_id = category_id
        subcat.save()

        return redirect('showsubcategories')









