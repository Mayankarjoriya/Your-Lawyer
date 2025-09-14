from django.shortcuts import render, redirect
from .forms import UserRegisterForm
from django.contrib.auth import get_user_model, login
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

User = get_user_model()



def home(request):
    return render(request, 'users/index.html')

@login_required
def client_page(request):
    return render(request, 'users/client_page.html')


@login_required
def lawyer_page(request):
    return render(request, 'users/lawyer_page.html')


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user= form.save()
            login(request, user)

            if user.role == 'client':
                return redirect('client-page')
            elif user.role == 'lawyer':
                return redirect('lawyer-page')
            else:
                return HttpResponse(f"Error: {user.role} is invalid")
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})
