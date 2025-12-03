from django.contrib import admin
from .models import Report
from django.utils.html import format_html
# Register your models here.

@admin.register(Report)
class Report(admin.ModelAdmin):
    list_display = ('id', 'category', 'author_link', 'author_role', 'created_at')
    search_fields = ('category', 'message', 'author__username')
    list_filter = ('category', 'created_at', 'author__is_staff', 'author__is_superuser')

    ordering = ('-created_at',)
    
    def author_link(self, obj):
        return format_html(
            '<a href="/admin/auth/user/{}/change/">{}</a>',
            obj.author.id,
            obj.author.username
        )
    author_link.short_description = 'Author'
    
    def author_role(self, obj):
        if obj.author.is_superuser:
            return 'Admin'
        elif obj.author.is_staff:
            return 'Staff'
        else:
            return 'User'
    author_role.short_description = 'Role'