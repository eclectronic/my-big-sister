
from django.contrib import admin
from .models import HomePageSection, WidgetCustomization

@admin.register(HomePageSection)
class HomePageSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'section_type', 'is_active', 'order', 'created_at')
    list_filter = ('section_type', 'is_active', 'created_at')
    search_fields = ('title', 'content')
    list_editable = ('is_active', 'order')
    fields = ('title', 'content', 'section_type', 'youtube_video_id', 'is_active', 'order')
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new object
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

@admin.register(WidgetCustomization)
class WidgetCustomizationAdmin(admin.ModelAdmin):
    list_display = ('widget_name', 'custom_title', 'is_enabled')
    list_editable = ('is_enabled',)
