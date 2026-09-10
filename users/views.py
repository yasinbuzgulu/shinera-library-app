from django.utils.translation import gettext_lazy as _
import random
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import re
from .forms import UserCreateForm, UserEditForm
from .models import ThemePreference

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
            messages.success(request, _("Your password has been successfully reset via SMS."))
            # Clean up session
            if 'sms_otp' in request.session:
                del request.session['sms_otp']
            if 'sms_phone' in request.session:
                del request.session['sms_phone']
                
            return redirect('/accounts/login/') 
        else:
            messages.error(request, _("Invalid OTP code. Please try again."))
            
    return render(request, 'users/sms_reset_verify.html')


def is_staff_user(user):
    return user.is_authenticated and user.is_staff


def user_list_response(request):
    users = get_user_model().objects.order_by('username')
    return render(request, 'users/partials/user_list.html', {'users': users})


@login_required
@user_passes_test(is_staff_user)
def user_list(request):
    if request.headers.get('HX-Request') != 'true':
        users = get_user_model().objects.order_by('username')
        return render(request, 'users/user_list.html', {'users': users})
    return user_list_response(request)


@login_required
@user_passes_test(is_staff_user)
def user_create(request):
    form = UserCreateForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.email = form.cleaned_data.get('email', '')
        user.first_name = form.cleaned_data.get('first_name', '')
        user.last_name = form.cleaned_data.get('last_name', '')
        user.is_active = form.cleaned_data.get('is_active', True)
        user.is_staff = form.cleaned_data.get('is_staff', False)
        user.save()
        return user_list_response(request)

    return render(request, 'users/partials/user_form.html', {
        'form': form,
        'form_title': _('Add User'),
        'submit_label': _('Save User'),
    })


@login_required
@user_passes_test(is_staff_user)
def user_edit(request, user_id):
    user = get_object_or_404(get_user_model(), id=user_id)
    form = UserEditForm(request.POST or None, instance=user)
    if request.method == 'POST' and form.is_valid():
        updated_user = form.save(commit=False)
        updated_user.email = form.cleaned_data.get('email', '')
        updated_user.first_name = form.cleaned_data.get('first_name', '')
        updated_user.last_name = form.cleaned_data.get('last_name', '')
        updated_user.is_active = form.cleaned_data.get('is_active', False)
        updated_user.is_staff = form.cleaned_data.get('is_staff', False)
        updated_user.save()
        return user_list_response(request)

    return render(request, 'users/partials/user_form.html', {
        'form': form,
        'form_title': _('Edit User'),
        'submit_label': _('Save Changes'),
        'editing_user': user,
    })


@login_required
@user_passes_test(is_staff_user)
def user_delete(request, user_id):
    user = get_object_or_404(get_user_model(), id=user_id)
    if request.method == 'POST' and user != request.user:
        user.delete()
    return user_list_response(request)


@login_required
@require_POST
def save_theme_preference(request):
    theme_mode = request.POST.get('theme_mode', ThemePreference.ThemeMode.SYSTEM)
    accent_color = request.POST.get('accent_color', '#4f46e5')

    if theme_mode not in ThemePreference.ThemeMode.values:
        return JsonResponse({'error': 'Invalid theme mode'}, status=400)
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', accent_color):
        return JsonResponse({'error': 'Invalid accent color'}, status=400)

    preference, _ = ThemePreference.objects.get_or_create(user=request.user)
    preference.theme_mode = theme_mode
    preference.accent_color = accent_color
    preference.save(update_fields=['theme_mode', 'accent_color', 'updated_at'])
    return JsonResponse({'theme_mode': theme_mode, 'accent_color': accent_color})


import json
from .models import UserTour

@login_required
@require_POST
def update_tour_status(request):
    try:
        data = json.loads(request.body)
        tour_key = data.get('tour_key')
        version = data.get('version', 1)
        status = data.get('status')

        if not tour_key or status not in ['completed', 'dismissed']:
            return JsonResponse({'error': 'Invalid parameters'}, status=400)

        tour, created = UserTour.objects.update_or_create(
            user=request.user,
            tour_key=tour_key,
            defaults={'version': version, 'status': status}
        )
        return JsonResponse({'success': True, 'tour_key': tour.tour_key, 'status': tour.status})
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
