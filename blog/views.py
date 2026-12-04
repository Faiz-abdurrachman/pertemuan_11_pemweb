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
# Fungsi : Proses daftar akun, cek username+password, buat sesi, & logout
# Aksi   : Tempel (paste) kode Langkah 3 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 4] PROTECTED VIEWS DENGAN @login_required
# Fungsi : Melindungi halaman /dashboard/ dan /profile/ khusus user login
# Aksi   : Tempel (paste) kode Langkah 4 tepat di bawah garis ini:
# ---------------------------------------------------------------------
