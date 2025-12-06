
import logging
import asyncio
from telethon import TelegramClient
from .config import TELEGRAM_API_ID, TELEGRAM_API_HASH, TELEGRAM_SESSION_NAME, TARGET_CHANNELS
from .parser import TelegramParser
from api.models import SocialMediaPost, Platform

logger = logging.getLogger(__name__)

class TelegramService:
    def __init__(self):
        self.client = None
        self.parser = TelegramParser()
        self._initialize_client()

    def _initialize_client(self):
        if TELEGRAM_API_ID and TELEGRAM_API_HASH:
            try:
                # We need to handle the loop carefully in a synchronous context like Celery
                self.loop = asyncio.new_event_loop()
                asyncio.set_event_loop(self.loop)
                self.client = TelegramClient(TELEGRAM_SESSION_NAME, int(TELEGRAM_API_ID), TELEGRAM_API_HASH, loop=self.loop)
            except Exception as e:
                logger.error(f"Telegram client initialization failed: {str(e)}")
        else:
            logger.warning("Telegram credentials not provided.")

    def collect_messages(self):
        if not self.client:
            logger.warning("Telegram client not initialized. Skipping collection.")
            return 0

        total_collected = 0
        
        try:
            self.loop.run_until_complete(self._collect_async())
            total_collected = self.collected_count
        except Exception as e:
            logger.error(f"Error in Telegram collection: {str(e)}")
        finally:
            # Clean up
            if self.client:
                self.loop.run_until_complete(self.client.disconnect())
            self.loop.close()

        return total_collected

    async def _collect_async(self):
        self.collected_count = 0
        await self.client.start()
        
        for channel in TARGET_CHANNELS:
            try:
                logger.info(f"Collecting Telegram messages from {channel}")
                # Get entity to ensure we can access it
                entity = await self.client.get_entity(channel)
                
                async for message in self.client.iter_messages(entity, limit=10):
                    entry_data = self.parser.parse_message(message, channel)
                    if await self._save_post_async(entry_data):
                        self.collected_count += 1
            except Exception as e:
                logger.error(f"Error collecting from channel {channel}: {str(e)}")

    async def _save_post_async(self, entry_data):
        # Since Django ORM is synchronous, we wrap it
        from asgiref.sync import sync_to_async
        return await sync_to_async(self._save_post_sync)(entry_data)

    def _save_post_sync(self, entry_data):
        try:
            post, created = SocialMediaPost.objects.get_or_create(
                platform=Platform.TELEGRAM,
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
            logger.error(f"Error saving Telegram message {entry_data.get('external_id')}: {str(e)}")
            return False
