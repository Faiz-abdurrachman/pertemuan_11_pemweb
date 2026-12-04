from django.urls import path
from . import views

urlpatterns = [
    # Route dari Pertemuan 10 (sudah siap pakai)
    path('', views.post_list, name='home'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('about/', views.about, name='about'),

    # -----------------------------------------------------------------
    # [LANGKAH 5] ROUTE AUTENTIKASI & HALAMAN TERPROTEKSI
    # Aksi : Tempel (paste) 5 baris path auth tepat di bawah garis ini:
    # -----------------------------------------------------------------
]
