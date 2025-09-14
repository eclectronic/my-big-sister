
from django.urls import path
from . import views

app_name = 'admin_panel'

urlpatterns = [
    path('', views.admin_dashboard, name='admin_dashboard'),
    path('add-section/', views.add_section, name='add_section'),
    path('edit-section/<int:section_id>/', views.edit_section, name='edit_section'),
    path('delete-section/<int:section_id>/', views.delete_section, name='delete_section'),
    path('toggle-section/<int:section_id>/', views.toggle_section, name='toggle_section'),
    path('fetch-youtube-info/<str:video_id>/', views.fetch_youtube_info, name='fetch_youtube_info'),
]
