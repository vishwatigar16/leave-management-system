from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from django.db import transaction
from .forms import SignUpForm
from .models import Profile

@transaction.atomic
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            user.set_password(password)
            user.save()
            Profile.objects.create(user=user, role=role)
            login(request, user)
            messages.success(request, 'Account created successfully.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})
