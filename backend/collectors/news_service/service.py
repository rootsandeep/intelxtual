
import logging
from newsapi import NewsApiClient
from .config import NEWS_API_KEY, TARGET_KEYWORDS
from .parser import NewsParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class NewsService:
    def __init__(self):
        self.client = None
        self.parser = NewsParser()
        self._authenticate()

    def _authenticate(self):
        if NEWS_API_KEY:
            try:
                self.client = NewsApiClient(api_key=NEWS_API_KEY)
                logger.info("Successfully authenticated with NewsAPI.")
            except Exception as e:
                logger.error(f"NewsAPI authentication failed: {str(e)}")
        else:
            logger.warning("NewsAPI Key not provided.")

    def collect_news(self, query=None):
        if not self.client:
            logger.warning("NewsAPI client not initialized. Skipping collection.")
            return 0

        total_collected = 0
        
        # Use provided query or default keywords
        search_terms = [query] if query else TARGET_KEYWORDS
        
        for keyword in search_terms:
            try:
                logger.info(f"Searching news for keyword: {keyword}")
                # Search top headlines
                response = self.client.get_top_headlines(
                    q=keyword,
                    language='en',
                    page_size=10
                )

                if response['status'] != 'ok':
                    logger.error(f"NewsAPI returned error: {response.get('message')}")
                    continue

                for article in response['articles']:
                    entry_data = self.parser.parse_article(article)
                    if self._save_post(entry_data):
                        total_collected += 1

            except Exception as e:
                logger.error(f"Error collecting news for {keyword}: {str(e)}")
        
        return total_collected

    def _save_post(self, entry_data):
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.NEWS,
                external_id=entry_data['external_id'],
                defaults={
                    'author': entry_data['author'],
                    'content': entry_data['content'],
                    'url': entry_data['url'],
                    'published_at': entry_data['published_at'],
                    'likes_count': entry_data['likes_count'],
                    'shares_count': entry_data['shares_count'],
                    'comments_count': entry_data['comments_count'],
                    'views_count': entry_data['views_count']
                }
            )
            return created
        except Exception as e:
            logger.error(f"Error saving news article {entry_data.get('external_id')}: {str(e)}")
            return False
