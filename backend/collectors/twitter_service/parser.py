
from django.utils import timezone
from datetime import datetime

class TwitterParser:
    def parse_tweet(self, tweet, users_dict=None):
        """
        Parses a Tweepy Tweet object into a standardized dictionary.
        """
        author_id = tweet.author_id
        author_name = "Unknown"
        if users_dict and author_id in users_dict:
            author_name = users_dict[author_id].username

        return {
            'external_id': str(tweet.id),
            'author': author_name,
            'content': tweet.text,
            'url': f"https://twitter.com/user/status/{tweet.id}",
            'published_at': tweet.created_at, # Tweepy returns datetime object
            'likes_count': tweet.public_metrics['like_count'],
            'shares_count': tweet.public_metrics['retweet_count'],
            'comments_count': tweet.public_metrics['reply_count'],
            'views_count': tweet.public_metrics.get('impression_count', 0)
        }
