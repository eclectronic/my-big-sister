
from django.db import models
from django.contrib.auth.models import User
from googleapiclient.discovery import build
from django.conf import settings

class HomePageSection(models.Model):
    SECTION_TYPES = [
        ('announcement', 'Announcement'),
        ('tip', 'Tip of the Day'),
        ('quote', 'Quote'),
        ('widget_note', 'Widget Note'),
        ('youtube_video', 'YouTube Video'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    section_type = models.CharField(max_length=20, choices=SECTION_TYPES, default='announcement')
    youtube_video_id = models.CharField(max_length=20, blank=True, null=True, help_text="YouTube video ID (for YouTube Video section type only)")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    class Meta:
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.get_section_type_display()}: {self.title}"
    
    def get_youtube_video_id(self):
        """Return the YouTube video ID"""
        return self.youtube_video_id
    
    @staticmethod
    def fetch_youtube_video_info(video_id):
        """Fetch video title and channel name from YouTube API"""
        try:
            youtube = build('youtube', 'v3', developerKey=getattr(settings, 'YOUTUBE_API_KEY', ''))
            request = youtube.videos().list(
                part='snippet',
                id=video_id
            )
            response = request.execute()
            
            if response['items']:
                snippet = response['items'][0]['snippet']
                return {
                    'title': snippet['title'],
                    'channel_name': snippet['channelTitle'],
                    'description': snippet.get('description', '')[:500]  # Limit description length
                }
        except Exception as e:
            print(f"Error fetching YouTube data: {e}")
        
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
