from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Post


# Views dari Pertemuan 10 (sudah siap pakai)
def post_list(request):
    cari = request.GET.get('cari', '')
    kat = request.GET.get('kategori', '')

    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    if cari:
        posts = posts.filter(title__icontains=cari)
    if kat:
        posts = posts.filter(category__slug=kat)

    context = {
        'posts': posts,
        'categories': Category.objects.all(),
        'total': Post.objects.filter(is_published=True).count(),
        'cari': cari,
        'kat': kat,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, id):
    post = get_object_or_404(Post, id=id, is_published=True)
    return render(request, 'blog/post_detail.html', {'post': post})


def about(request):
    return render(request, 'blog/about.html')


# ---------------------------------------------------------------------
# [LANGKAH 3] AUTH VIEWS: REGISTER, LOGIN & LOGOUT
# ---------------------------------------------------------------------
from .forms import RegisterForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registrasi berhasil! Silakan login.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Selamat datang, {user.username}!')
            return redirect('dashboard')
        messages.error(request, 'Username atau password salah.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Anda telah logout.')
    return redirect('home')


# ---------------------------------------------------------------------
# [LANGKAH 4] PROTECTED VIEWS DENGAN @login_required
# ---------------------------------------------------------------------
@login_required
def dashboard(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'dashboard.html', {'user': request.user, 'posts': posts})


@login_required
def profile(request):
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', '').strip()
        request.user.email = request.POST.get('email', '').strip()
        request.user.save()
        messages.success(request, 'Profil berhasil diperbarui!')
        return redirect('profile')
    return render(request, 'profile.html', {'user': request.user})
