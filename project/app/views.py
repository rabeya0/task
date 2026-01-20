from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.contrib.auth import update_session_auth_hash
from app.models import *
from decimal import Decimal

def home(r):
    return render(r,'home.html')

def log_inpage(r):

    return render(r,'log_inpage.html')

def sign_uppage(r):
    if r.method=='POST':
        username=r.POST.get('username')
        email=r.POST.get('email')
        user_type=r.POST.get('user_type')
        password=r.POST.get('password')
        confirm_password=r.POST.get('confirm_password')

        user_exists=Coustomuser.objects.filter(username=username).exists()
        if user_exists:
            messages.warning(r,'user already exits')
            return redirect('log_inpage')
        if password==confirm_password:
            username=username,
            email=email,
            user_type=user_type,
            password=password,
    else:
        messages.warning(r,'both password not matched')
        return redirect('log_inpage')


    return render(r,'sign_uppage.html')

def log_outpage(r):
    return None

def change_password(r):
    return render(r,'change_password.html')

def joblist(r):
    return render(r,'joblist.html')

def addjob(r):
    return render(r,'addjob.html')

def edit_job(r):
    return render(r,'edit_job.html')

def delete_job(r):
    return render(r,'delete_job.html')
