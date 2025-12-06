
import logging
import praw
from .config import REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USER_AGENT, TARGET_SUBREDDITS
from .parser import RedditParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class RedditService:
    def __init__(self):
        self.reddit = None
        self.parser = RedditParser()
        self._authenticate()

    def _authenticate(self):
        if REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET:
            try:
                self.reddit = praw.Reddit(
                    client_id=REDDIT_CLIENT_ID,
                    client_secret=REDDIT_CLIENT_SECRET,
                    user_agent=REDDIT_USER_AGENT
                )
                logger.info("Successfully authenticated with Reddit.")
            except Exception as e:
                logger.error(f"Reddit authentication failed: {str(e)}")
        else:
            logger.warning("Reddit credentials not provided.")

    def collect_posts(self, query=None):
        if not self.reddit:
            logger.warning("Reddit client not initialized. Skipping collection.")
            return 0

        total_collected = 0
        
        if query:
            try:
                logger.info(f"Searching Reddit for: {query}")
                # Search across all subreddits
                for submission in self.reddit.subreddit("all").search(query, limit=10, sort='new'):
                    entry_data = self.parser.parse_submission(submission)
                    if self._save_post(entry_data):
                        total_collected += 1
            except Exception as e:
                logger.error(f"Error searching Reddit for {query}: {str(e)}")
        else:
            for subreddit_name in TARGET_SUBREDDITS:
                try:
                    logger.info(f"Collecting Reddit posts from r/{subreddit_name}")
                    subreddit = self.reddit.subreddit(subreddit_name)
                    
                    # Fetch new posts
                    for submission in subreddit.new(limit=10):
                        entry_data = self.parser.parse_submission(submission)
                        if self._save_post(entry_data):
                            total_collected += 1

                except Exception as e:
                    logger.error(f"Error collecting Reddit posts from r/{subreddit_name}: {str(e)}")
        
        return total_collected

    def _save_post(self, entry_data):
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.REDDIT,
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
            logger.error(f"Error saving Reddit post {entry_data.get('external_id')}: {str(e)}")
            return False
