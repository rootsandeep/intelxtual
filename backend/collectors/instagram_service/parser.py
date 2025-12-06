
from django.utils import timezone
from datetime import datetime

class InstagramParser:
    def parse_post(self, post):
        """
        Parses an Instaloader Post object into a standardized dictionary.
        """
        return {
            'external_id': post.shortcode,
            'author': post.owner_username,
            'content': post.caption if post.caption else '',
            'url': f"https://www.instagram.com/p/{post.shortcode}/",
            'published_at': timezone.make_aware(post.date_local) if timezone.is_naive(post.date_local) else post.date_local,
            'likes_count': post.likes,
            'comments_count': post.comments,
            'views_count': post.video_view_count if post.is_video else 0,
            'is_video': post.is_video
        }
