import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model

def send_sms_otp(phone, otp):
    # DUMMY SMS SERVICE
    print(f"\n{'='*40}")
    print(f"MOCK SMS SERVICE - DO NOT USE IN PROD")
    print(f"To: {phone}")
    print(f"Message: Your Library SaaS reset code is {otp}")
    print(f"{'='*40}\n")

def sms_reset_request(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        
        # Simulate generating OTP and saving in session
        otp = str(random.randint(100000, 999999))
        request.session['sms_otp'] = otp
        request.session['sms_phone'] = phone
        
        send_sms_otp(phone, otp)
        
        return redirect('sms_reset_verify')
        
    return render(request, 'users/sms_reset_request.html')

def sms_reset_verify(request):
    if request.method == 'POST':
        otp = request.POST.get('otp')
        password = request.POST.get('password')
        
        if otp == request.session.get('sms_otp'):
            # In a real app we would find the user by phone and set the password here.
            # user.set_password(password)
            # user.save()
            messages.success(request, "Your password has been successfully reset via SMS.")
            # Clean up session
            if 'sms_otp' in request.session:
                del request.session['sms_otp']
            if 'sms_phone' in request.session:
                del request.session['sms_phone']
                
            return redirect('/accounts/login/') 
        else:
            messages.error(request, "Invalid OTP code. Please try again.")
            
    return render(request, 'users/sms_reset_verify.html')
