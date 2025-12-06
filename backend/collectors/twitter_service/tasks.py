
from celery import shared_task
from .service import TwitterService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_twitter_task(query=None):
    """
    Celery task to collect Tweets.
    """
    try:
        service = TwitterService()
        count = service.collect_tweets(query=query)
        return f"Successfully collected {count} tweets."
    except Exception as e:
        logger.error(f"Error in collect_twitter_task: {str(e)}")
        return f"Failed to collect tweets: {str(e)}"
