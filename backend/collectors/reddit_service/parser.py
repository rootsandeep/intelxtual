
from django.utils import timezone
from datetime import datetime

class RedditParser:
    def parse_submission(self, submission):
        """
        Parses a PRAW Submission object into a standardized dictionary.
        """
        published_at = datetime.fromtimestamp(submission.created_utc)
        published_at = timezone.make_aware(published_at)

        return {
            'external_id': submission.id,
            'author': str(submission.author) if submission.author else '[deleted]',
            'content': f"{submission.title}\n\n{submission.selftext}",
            'url': f"https://www.reddit.com{submission.permalink}",
            'published_at': published_at,
            'likes_count': submission.score, # Reddit score is roughly likes - dislikes
            'shares_count': 0, # Not directly available
            'comments_count': submission.num_comments,
            'views_count': 0 # Not available via API
        }
