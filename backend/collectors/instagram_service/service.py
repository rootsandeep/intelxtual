
import logging
import instaloader
from .config import INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD, TARGET_ACCOUNTS, TARGET_HASHTAGS
from .parser import InstagramParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class InstagramService:
    def __init__(self):
        self.loader = instaloader.Instaloader()
        self.parser = InstagramParser()
        self._login()

    def _login(self):
        if INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD:
            try:
                self.loader.login(INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD)
                logger.info("Successfully logged in to Instagram.")
            except Exception as e:
                logger.error(f"Instagram login failed: {str(e)}")
        else:
            logger.warning("Instagram credentials not provided. Running in anonymous mode (limited access).")

    def collect_by_account(self, username):
        logger.info(f"Collecting Instagram posts for account: {username}")
        count = 0
        try:
            profile = instaloader.Profile.from_username(self.loader.context, username)
            for post in profile.get_posts():
                # Limit to recent posts to avoid scraping everything every time
                # For now, let's just grab the first 10 for demo purposes
                if count >= 10:
                    break
                
                entry_data = self.parser.parse_post(post)
                if self._save_post(entry_data):
                    count += 1
        except Exception as e:
            logger.error(f"Error collecting Instagram posts for {username}: {str(e)}")
        return count

    def collect_all(self):
        total_collected = 0
        for account in TARGET_ACCOUNTS:
            total_collected += self.collect_by_account(account)
        return total_collected

    def _save_post(self, entry_data):
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.INSTAGRAM,
                external_id=entry_data['external_id'],
                defaults={
                    'author': entry_data['author'],
                    'content': entry_data['content'],
                    'url': entry_data['url'],
                    'published_at': entry_data['published_at'],
                    'likes_count': entry_data['likes_count'],
                    'shares_count': 0, # Instagram doesn't expose share count easily
                    'comments_count': entry_data['comments_count'],
                    'views_count': entry_data['views_count']
                }
            )
            return created
        except Exception as e:
            logger.error(f"Error saving Instagram post {entry_data.get('external_id')}: {str(e)}")
            return False
