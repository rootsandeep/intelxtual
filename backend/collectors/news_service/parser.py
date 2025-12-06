
from django.utils import timezone
from datetime import datetime

class NewsParser:
    def parse_article(self, article):
        """
        Parses a NewsAPI article object into a standardized dictionary.
        """
        published_at = datetime.strptime(article['publishedAt'], "%Y-%m-%dT%H:%M:%SZ")
        published_at = timezone.make_aware(published_at)

        return {
            'external_id': article['url'], # URL is unique enough
            'author': article['source']['name'],
            'content': f"{article['title']}\n\n{article['description']}",
            'url': article['url'],
            'published_at': published_at,
            'likes_count': 0,
            'shares_count': 0,
            'comments_count': 0,
            'views_count': 0
        }
