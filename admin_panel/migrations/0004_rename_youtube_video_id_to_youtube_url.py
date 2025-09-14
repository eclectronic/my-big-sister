# Generated manually to rollback YouTube API fetching feature

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('admin_panel', '0003_remove_homepagesection_youtube_url_and_more'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='homepagesection',
            name='youtube_video_id',
        ),
        migrations.AddField(
            model_name='homepagesection',
            name='youtube_url',
            field=models.URLField(blank=True, null=True, help_text='YouTube video URL (for YouTube Video section type only)'),
        ),
    ]