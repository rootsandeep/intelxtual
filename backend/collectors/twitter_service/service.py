
import logging
import tweepy
from .config import TWITTER_BEARER_TOKEN, TARGET_KEYWORDS
from .parser import TwitterParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class TwitterService:
    def __init__(self):
        self.client = None
        self.parser = TwitterParser()
        self._authenticate()

    def _authenticate(self):
        if TWITTER_BEARER_TOKEN:
            try:
                self.client = tweepy.Client(bearer_token=TWITTER_BEARER_TOKEN)
                logger.info("Successfully authenticated with Twitter.")
            except Exception as e:
                logger.error(f"Twitter authentication failed: {str(e)}")
        else:
            logger.warning("Twitter Bearer Token not provided.")

    def collect_tweets(self, query=None):
        if not self.client:
            logger.warning("Twitter client not initialized. Skipping collection.")
            return 0

        total_collected = 0
        
        # Use provided query or default keywords
        search_terms = [query] if query else TARGET_KEYWORDS
        
        for keyword in search_terms:
            try:
                logger.info(f"Searching tweets for keyword: {keyword}")
                # Search recent tweets
                response = self.client.search_recent_tweets(
                    query=f"{keyword} -is:retweet lang:en",
                    tweet_fields=['created_at', 'public_metrics', 'author_id'],
                    expansions=['author_id'],
                    max_results=10
                )

                if not response.data:
                    continue

                users_dict = {}
                if response.includes and 'users' in response.includes:
                    users_dict = {user.id: user for user in response.includes['users']}

                for tweet in response.data:
                    entry_data = self.parser.parse_tweet(tweet, users_dict)
                    if self._save_post(entry_data):
                        total_collected += 1

            except Exception as e:
                logger.error(f"Error collecting tweets for {keyword}: {str(e)}")
        
        return total_collected

    def _save_post(self, entry_data):
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.TWITTER,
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
            logger.error(f"Error saving tweet {entry_data.get('external_id')}: {str(e)}")
            return False
