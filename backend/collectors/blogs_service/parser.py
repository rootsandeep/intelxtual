
import feedparser
from datetime import datetime
from time import mktime
from django.utils import timezone

class BlogParser:
    def parse_feed(self, feed_url):
        """
        Parses an RSS feed and returns a list of standardized dictionaries.
        """
        feed = feedparser.parse(feed_url)
        parsed_entries = []

        for entry in feed.entries:
            published_at = timezone.now()
            if hasattr(entry, 'published_parsed'):
                published_at = datetime.fromtimestamp(mktime(entry.published_parsed))
                published_at = timezone.make_aware(published_at) if timezone.is_naive(published_at) else published_at

            parsed_entries.append({
                'external_id': entry.id if hasattr(entry, 'id') else entry.link,
                'author': entry.author if hasattr(entry, 'author') else feed.feed.get('title', 'Unknown'),
                'content': entry.summary if hasattr(entry, 'summary') else entry.title,
                'url': entry.link,
                'published_at': published_at,
                'title': entry.title
            })
        
        return parsed_entries
