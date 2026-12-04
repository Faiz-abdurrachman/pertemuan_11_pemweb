from django.contrib import admin
from .models import Category, Post

# ---------------------------------------------------------------------
# [LANGKAH 4] CUSTOM DJANGO ADMIN (LIST DISPLAY, FILTER, SEARCH, SLUG)
# ---------------------------------------------------------------------
admin.site.site_header = 'Admin Blog Kampus'
admin.site.site_title = 'Blog Kampus'
admin.site.index_title = 'Kelola Artikel & Kategori'


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'post_count')
    prepopulated_fields = {'slug': ('name',)}

    def post_count(self, obj):
        return obj.posts.count()
    post_count.short_description = 'Jumlah Artikel'


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'is_published', 'created_at')
    list_filter = ('is_published', 'category', 'created_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}


admin.site.register(Category, CategoryAdmin)
admin.site.register(Post, PostAdmin)
