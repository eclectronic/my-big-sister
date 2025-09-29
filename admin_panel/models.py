
from django.db import models
from django.contrib.auth.models import User

class HomePageSection(models.Model):
    SECTION_TYPES = [
        ('announcement', 'Announcement'),
        ('tip', 'Tip of the Day'),
        ('quote', 'Quote'),
        ('widget_note', 'Widget Note'),
        ('youtube_video', 'How do I...'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    section_type = models.CharField(max_length=20, choices=SECTION_TYPES, default='announcement')
    youtube_url = models.URLField(blank=True, null=True, help_text="YouTube video URL (for YouTube Video section type only)")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    class Meta:
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.get_section_type_display()}: {self.title}"
    
    def get_youtube_video_id(self):
        """Extract YouTube video ID from URL (supports regular videos and Shorts)"""
        if not self.youtube_url:
            return None
        
        # Regular YouTube video
        if 'youtube.com/watch?v=' in self.youtube_url:
            return self.youtube_url.split('watch?v=')[1].split('&')[0]
        # YouTube Shorts
        elif 'youtube.com/shorts/' in self.youtube_url:
            return self.youtube_url.split('shorts/')[1].split('?')[0]
        # Shortened YouTube URL
        elif 'youtu.be/' in self.youtube_url:
            return self.youtube_url.split('youtu.be/')[1].split('?')[0]
        # Embed URL
        elif 'youtube.com/embed/' in self.youtube_url:
            return self.youtube_url.split('embed/')[1].split('?')[0]
        
        return None
    
    def get_youtube_thumbnail_url(self):
        """Get YouTube thumbnail URL with fallback"""
        video_id = self.get_youtube_video_id()
        if video_id:
            # Try maxresdefault first, but hqdefault is more reliable fallback
            return f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
        return None

class WidgetCustomization(models.Model):
    WIDGET_CHOICES = [
        ('did-i', 'Did I...'),
        ('when-is', 'When is...'),
        ('where-is', 'Where is...'),
    ]
    
    widget_name = models.CharField(max_length=20, choices=WIDGET_CHOICES)
    custom_title = models.CharField(max_length=100, blank=True)
    custom_description = models.TextField(blank=True)
    is_enabled = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ['widget_name']
    
    def __str__(self):
        return f"{self.get_widget_name_display()} customization"
