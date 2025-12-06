
from django.utils import timezone
from datetime import datetime

class YouTubeParser:
    def parse_video(self, item):
        """
        Parses a YouTube API video item into a standardized dictionary.
        """
        snippet = item['snippet']
        statistics = item.get('statistics', {})
        
        published_at = datetime.strptime(snippet['publishedAt'], "%Y-%m-%dT%H:%M:%SZ")
        published_at = timezone.make_aware(published_at)

        return {
            'external_id': item['id'],
            'author': snippet['channelTitle'],
            'content': f"{snippet['title']}\n\n{snippet['description']}",
            'url': f"https://www.youtube.com/watch?v={item['id']}",
            'published_at': published_at,
            'likes_count': int(statistics.get('likeCount', 0)),
            'shares_count': 0, # Not available via API
            'comments_count': int(statistics.get('commentCount', 0)),
            'views_count': int(statistics.get('viewCount', 0))
        }
