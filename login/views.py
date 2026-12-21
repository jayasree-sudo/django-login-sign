from django.shortcuts import render
from login.models import users
from django.http import HttpResponse
from django.db.models import Q
# Create your views here.
def loginpage(request):
    r=render(request,'login.html')
    return r
def signpage(request):
    r=render(request,'signup.html')
    return r
def signup(request):
    if request.method=="POST":
        name=request.POST.get('name','Tony')
        username=request.POST.get('username')
        password=request.POST.get('password')
        msgv=''
        qs_sign=users.objects.create(name=name,username=username,password=password)
        # qs_sign=users(name,username,password)
        # qs_sign.save()
    return render(request,'login.html',context={'msgv':'USER CREATED ! NOW YOU CAN LOGIN'})
def loginup(request):
    username_r=request.POST.get('username')
    password_r=request.POST.get('password')
    # qs_login=users.objects.all()
    try:
        user=users.objects.get(Q(username=username_r)& Q(password=password_r))
        response=render(request,'welcome.html',context={'username':username_r})
        return response
    except:
        msgi="Invalid Username or Password"
        response=render(request,'login.html',context={'msgi':msgi})
        return response

    # for i in qs_login:
    #     if i.username==username_r and i.password==password_r:
    #         response=render(request,'welcome.html',context={'username':i.username})
    #         break
    # else:
    #     msgi="Invalid username or password"
    #     response=render(request,'login.html',context={'msgi':msgi})
    # return response

   

