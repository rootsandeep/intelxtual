
import logging
from googleapiclient.discovery import build
from .config import YOUTUBE_API_KEY, TARGET_KEYWORDS
from .parser import YouTubeParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class YouTubeService:
    def __init__(self):
        self.youtube = None
        self.parser = YouTubeParser()
        self._authenticate()

    def _authenticate(self):
        if YOUTUBE_API_KEY:
            try:
                self.youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)
                logger.info("Successfully authenticated with YouTube.")
            except Exception as e:
                logger.error(f"YouTube authentication failed: {str(e)}")
        else:
            logger.warning("YouTube API Key not provided.")

    def collect_videos(self, query=None):
        if not self.youtube:
            logger.warning("YouTube client not initialized. Skipping collection.")
            return 0

        total_collected = 0
        
        # Use provided query or default keywords
        search_terms = [query] if query else TARGET_KEYWORDS
        
        for keyword in search_terms:
            try:
                logger.info(f"Searching YouTube videos for keyword: {keyword}")
                # Search for videos
                search_response = self.youtube.search().list(
                    q=keyword,
                    part='id,snippet',
                    maxResults=10,
                    type='video',
                    order='date'
                ).execute()

                video_ids = [item['id']['videoId'] for item in search_response.get('items', [])]
                
                if not video_ids:
                    continue

                # Get video details for statistics
                videos_response = self.youtube.videos().list(
                    id=','.join(video_ids),
                    part='id,snippet,statistics'
                ).execute()

                for item in videos_response.get('items', []):
                    entry_data = self.parser.parse_video(item)
                    if self._save_post(entry_data):
                        total_collected += 1

            except Exception as e:
                logger.error(f"Error collecting YouTube videos for {keyword}: {str(e)}")
        
        return total_collected

    def _save_post(self, entry_data):
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.YOUTUBE,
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
            logger.error(f"Error saving YouTube video {entry_data.get('external_id')}: {str(e)}")
            return False
