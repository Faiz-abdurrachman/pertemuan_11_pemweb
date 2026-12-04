from django.urls import path
from . import views

urlpatterns = [
    # Route dari Pertemuan 10 (sudah siap pakai)
    path('', views.post_list, name='home'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('about/', views.about, name='about'),

    # -----------------------------------------------------------------
    # [LANGKAH 5] ROUTE AUTENTIKASI & HALAMAN TERPROTEKSI
    # -----------------------------------------------------------------
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
]
