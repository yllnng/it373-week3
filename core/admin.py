from django.contrib import admin
from django.utils.html import format_html
from .models import Announcements

# Register your models here.

@admin.register(Announcements)
class AnnouncementsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created')

    def formatted_content(self, obj):
        # Converts \n newlines to <br> tags for display in admin
        return format_html("<br>".join(obj.content.splitlines()))
    formatted_content.short_description = "Content"