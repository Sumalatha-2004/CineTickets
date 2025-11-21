from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from django.core.mail import send_mail
from .forms import RegisterForm,LoginForm,IdentityForm,User,OTPForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .utils import get_otp,enc_uname,dec_uname
from django.utils import timezone
import datetime
from django.utils.encoding import force_str,force_bytes
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm,SetPasswordForm

# Create your views here.

def RegisterView(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            fname = form.cleaned_data['first_name']
            lname = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            send_mail(
                'Registration Successfull',
                'Hello ' +fname+ ' ' +lname+ ',\n\n You have successfully registered in movie ticket booking application',
                'sumayadav2406@gmail.com',
                [email],
                fail_silently=True
            )
            messages.success(request,'Your account has been created successfully')
            return redirect('display')
    form = RegisterForm()
    context={
        'form' : form
    }
    return render(request,'accounts/register.html',context)

def LoginView(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username,password=password)
            if user is not None:
                if user.is_authenticated:
                    login(request,user)
                    messages.success(request,'You have logged in successfully')
                    return redirect('display')
        return HttpResponse('Invalid Credentials')
    form = LoginForm()
    context = {
        'form':form
    }
    return render(request,'accounts/login.html',context)

@login_required(login_url='/accounts/login/')
def HomeView(request):
    return render(request,'accounts/home.html')

def LogoutView(request):
    logout(request)
    messages.error(request,'You have logged out')
    return redirect('login')

def IdentifyView(request):
    if request.method == 'POST':
        form = IdentityForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            if User.objects.filter(username=username).exists():
                user = User.objects.get(username=username)
                otp = get_otp()
                time = timezone.now() + datetime.timedelta(minutes=1)
                user.otp = otp
                user.otp_expired = time
                email = user.email
                user.otp_verified = False
                user.save()
                send_mail(
                    'OTP verification',
                    f'Your OTP is {otp} enter the otp to reset the passowrd',
                    'sumayadav2406@gmail.com',
                    [email],
                    fail_silently=True,
                )
                messages.success(request,'User found otp has sent to registered email')
                en_uname = enc_uname(user.username)
                url = f'/accounts/verifyotp/{en_uname}/'
                return redirect(url)
            messages.error(request, 'User not found')
    
    form = IdentityForm()
    context = {
        'form': form
    }
    return render(request, 'accounts/identify.html', context)

# def otpView(request,en_uname):
#     username = dec_uname(en_uname)
#     if User.objects.filter(username=username).exists():
#         if request.method == 'POST':
#             otp = int(request.POST['otp'])
#             user = User.objects.get(username=username)
#             if timezone.now() <= user.otp_expired:
#                 if not user.otp_verified:
#                     if otp == user.otp:
#                         user.otp_verified = True
#                         user.save()
#                         messages.success(request,'OTP verified')
#                         url = f'/accounts/resetpassword/{en_uname}/'
#                         return redirect(url)
#                     else:
#                         messages.error(request,'Invalid OTP')
#                         return redirect('identify')
#                 messages.error(request,'OTP already verified')
#                 url = f'/accounts/resetpassword/{en_uname}/'
#                 return redirect(url)
#             messages.error(request,'OTP expired')
#             return redirect('identify')
#         return render(request,'accounts/otp.html',{'form':OTPForm()})
#     messages.error(request,'Invalid username')
#     return redirect('login')



def ResetpasswordView(request,en_uname):
    try:
        username = dec_uname(en_uname)
    except:
        messages.error(request, 'Invalid request')
        return redirect('login')
    if User.objects.filter(username=username).exists():
        user = User.objects.get(username=username)
        if request.method == 'POST':
            form = SetPasswordForm(user=user, data=request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Password reset successful')
                return redirect('login')
            else:
                messages.error(request, 'Password reset failed')
                return redirect('login')
        fm = SetPasswordForm(user=user)
        context = {
            'form': fm
        }
        return render(request, 'accounts/resetpassword.html', context)
    messages.error(request, 'Invalid Request')
    return redirect('login')

def otpView(request,en_uname):
    username = dec_uname(en_uname)
    if User.objects.filter(username=username).exists():
        if request.method == 'POST':
            form = OTPForm(request.POST)
            user = User.objects.get(username=username)
            if form.is_valid():
                otp = (
                    form.cleaned_data['otp1'] +
                    form.cleaned_data['otp2'] +
                    form.cleaned_data['otp3'] +
                    form.cleaned_data['otp4']
                )
                if timezone.now() <= user.otp_expired:
                    if not user.otp_verified:
                        if otp == str(user.otp):
                            user.otp_verified = True
                            user.save()
                            messages.success(request, 'OTP verified')
                            return redirect(f'/accounts/resetpassword/{en_uname}/')
                        else:
                            messages.error(request, 'Invalid OTP')
                    else:
                        messages.error(request, 'OTP already verified')
                        return redirect(f'/accounts/resetpassword/{en_uname}/')
                else:
                    messages.error(request, 'OTP expired')
                    return redirect(f'/accounts/identify/')
        form = OTPForm()
        context = {
            'form': form,
            'en_uname': en_uname
        }
        return render(request, 'accounts/otp.html', context)
    messages.error(request, 'Invalid username')
    return redirect('login')


@login_required(login_url='/accounts/login/')
def ResendOTPView(request, en_uname):
    username = dec_uname(en_uname)
    if User.objects.filter(username=username).exists():
        user = User.objects.get(username=username)
        otp = get_otp()
        expiry = timezone.now() + datetime.timedelta(minutes=1)
        user.otp = otp
        user.otp_expired = expiry
        user.otp_verified = False
        user.save()
        send_mail(
            'OTP Resent',
            f'Your new OTP is {otp}',
            'sumayadav2406@gmail.com',
            [user.email],
            fail_silently=True
        )
        messages.success(request, 'New OTP sent to your email.')
        return redirect('otp', en_uname=en_uname)
    messages.error(request, 'User not found')
    return redirect('login')
