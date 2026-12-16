from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    return render(request, 'home.html')


# ---------------------------------------------------------------------
# [LANGKAH 2A] FUNGSI DAFTAR & MASUK (REGISTER + LOGIN)
# Aksi : Tempel fungsi daftar() dan masuk() tepat di bawah garis ini
# ---------------------------------------------------------------------
def daftar(request):
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Akun berhasil dibuat. Silakan login.')
        return redirect('login')
    return render(request, 'register.html', {'form': form})


def masuk(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password'),
        )
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Username atau password salah.')
    return render(request, 'login.html')


# ---------------------------------------------------------------------
# [LANGKAH 2B] HALAMAN TERKUNCI @login_required & LOGOUT
# Aksi : Tempel fungsi dashboard() dan keluar() tepat di bawah garis ini
# ---------------------------------------------------------------------
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def keluar(request):
    logout(request)
    messages.info(request, 'Kamu sudah keluar dari akun.')
    return redirect('home')
