from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # -----------------------------------------------------------------
    # [LANGKAH 3] DAFTARKAN 4 ROUTE AUTENTIKASI
    # Aksi : Tempel 4 baris path() tepat di bawah garis ini
    # -----------------------------------------------------------------
    path('daftar/', views.daftar, name='daftar'),
    path('login/', views.masuk, name='login'),
    path('logout/', views.keluar, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
