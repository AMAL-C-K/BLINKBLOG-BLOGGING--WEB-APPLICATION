from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
import re

def signup(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        username= request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exist")
            return render(request, "signup.html",)
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username is already Exists")
            return render(request, "signup.html")
        elif not re.fullmatch(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!#%*?&]{8,}$', password):
            messages.error(request, 'password should be mix of  (0-9),(a-z),(A-Z) special characters ')
            return render(request, "signup.html")
        elif password!=confirm_password:
            messages.error(request,'Password not matching')
            return render(request, "signup.html")
        else:
            user = User(first_name=first_name,email=email,username=username)
            user.set_password(password)                                                    #password hashing
            user.save()
            login(request,user)
            return redirect('home')
    else:
        return render(request, 'signup.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, 'signin.html') 
    
    return render(request,'signin.html')
    
def signout(request):
    logout(request)
    return redirect('home')