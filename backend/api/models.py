from django.db import models
from django.utils import timezone

class Platform(models.TextChoices):
    TWITTER = 'twitter', 'Twitter'
    INSTAGRAM = 'instagram', 'Instagram'
    YOUTUBE = 'youtube', 'YouTube'
    REDDIT = 'reddit', 'Reddit'
    TELEGRAM = 'telegram', 'Telegram'
    NEWS = 'news', 'News'
    BLOGS = 'blogs', 'Blogs'

class SocialMediaPost(models.Model):
    platform = models.CharField(max_length=20, choices=Platform.choices)
    external_id = models.CharField(max_length=255, unique=True, help_text="ID from the source platform")
    author = models.CharField(max_length=255, blank=True, null=True)
    content = models.TextField()
    url = models.URLField(max_length=500, blank=True, null=True)
    published_at = models.DateTimeField()
    collected_at = models.DateTimeField(auto_now_add=True)
    
    # Metrics
    likes_count = models.IntegerField(default=0)
    shares_count = models.IntegerField(default=0)
    comments_count = models.IntegerField(default=0)
    views_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.platform} - {self.external_id}"

class AnalysisResult(models.Model):
    post = models.OneToOneField(SocialMediaPost, on_delete=models.CASCADE, related_name='analysis')
    sentiment_score = models.FloatField(help_text="-1.0 to 1.0")
    sentiment_label = models.CharField(max_length=50) # positive, negative, neutral
    
    # Crisis Detection
    is_crisis = models.BooleanField(default=False)
    crisis_score = models.FloatField(default=0.0)
    
    # Topics/Keywords (stored as JSON for flexibility)
    topics = models.JSONField(default=list)
    
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.post.id}"
