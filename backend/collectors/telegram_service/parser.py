
from django.utils import timezone
from datetime import datetime

class TelegramParser:
    def parse_message(self, message, channel_name):
        """
        Parses a Telethon Message object into a standardized dictionary.
        """
        published_at = message.date
        if timezone.is_naive(published_at):
            published_at = timezone.make_aware(published_at)

        return {
            'external_id': f"{channel_name}_{message.id}",
            'author': channel_name,
            'content': message.text or (message.caption if message.caption else '[Media]'),
            'url': f"https://t.me/{channel_name}/{message.id}",
            'published_at': published_at,
            'likes_count': 0, # Not directly available as likes
            'shares_count': message.forwards if hasattr(message, 'forwards') else 0,
            'comments_count': 0,
            'views_count': message.views if hasattr(message, 'views') else 0
        }
