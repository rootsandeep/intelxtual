
import logging
from .config import DEFAULT_RSS_FEEDS
from .parser import BlogParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class BlogsService:
    def __init__(self):
        self.parser = BlogParser()
        self.feeds = DEFAULT_RSS_FEEDS

    def collect_all(self):
        """
        Collects posts from all configured RSS feeds.
        """
        logger.info("Starting blogs collection...")
        total_collected = 0

        for feed_url in self.feeds:
            try:
                logger.info(f"Fetching feed: {feed_url}")
                entries = self.parser.parse_feed(feed_url)
                
                for entry in entries:
                    created = self._save_post(entry)
                    if created:
                        total_collected += 1
            except Exception as e:
                logger.error(f"Error collecting from {feed_url}: {str(e)}")

        logger.info(f"Blogs collection completed. New posts: {total_collected}")
        return total_collected

    def _save_post(self, entry_data):
        """
        Saves a single post to the database if it doesn't exist.
        """
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.BLOGS,
                external_id=entry_data['external_id'],
                defaults={
                    'author': entry_data['author'],
                    'content': f"{entry_data['title']}\n\n{entry_data['content']}",
                    'url': entry_data['url'],
                    'published_at': entry_data['published_at'],
                    'likes_count': 0,
                    'shares_count': 0,
                    'comments_count': 0,
                    'views_count': 0
                }
            )
            return created
        except Exception as e:
            logger.error(f"Error saving blog post {entry_data.get('external_id')}: {str(e)}")
            return False
