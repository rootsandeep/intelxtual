import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from collectors.twitter_service.service import TwitterService

def populate():
    print("Starting Twitter collection...")
    service = TwitterService()
    service.collect_and_save("tech")
    print("Collection complete.")

if __name__ == '__main__':
    populate()
