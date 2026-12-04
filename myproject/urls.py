from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # [LANGKAH 6B] Sambungkan semua URL milik app 'blog':
    path('', include('blog.urls')),
]
