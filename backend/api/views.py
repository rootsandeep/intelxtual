from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import SocialMediaPost
from .serializers import SocialMediaPostSerializer

from rest_framework.decorators import api_view
from rest_framework.response import Response
from collectors.twitter_service.tasks import collect_twitter_task
from collectors.instagram_service.tasks import collect_instagram_task
from collectors.youtube_service.tasks import collect_youtube_task
from collectors.reddit_service.tasks import collect_reddit_task
from collectors.telegram_service.tasks import collect_telegram_task
from collectors.news_service.tasks import collect_news_task
from collectors.blogs_service.tasks import collect_blogs_task

@api_view(['POST'])
def trigger_collection(request):
    platform = request.data.get('platform')
    query = request.data.get('query') # Get search query
    
    tasks = {
        'twitter': collect_twitter_task,
        'instagram': collect_instagram_task,
        'youtube': collect_youtube_task,
        'reddit': collect_reddit_task,
        'telegram': collect_telegram_task,
        'news': collect_news_task,
        'blogs': collect_blogs_task
    }
    
    if platform == 'all':
        started_tasks = []
        for p, task_func in tasks.items():
            # Trigger all tasks with query
            task = task_func.delay(query=query)
            started_tasks.append(p)
        
        return Response({
            "status": "success",
            "message": f"Collection started for all platforms with query: {query}",
            "platforms": started_tasks
        })

    if platform not in tasks:
        return Response({
            "status": "error", 
            "message": f"Invalid platform. Available: {', '.join(tasks.keys())}"
        }, status=400)
        
    # Trigger the task asynchronously with query
    task = tasks[platform].delay(query=query)
    
    return Response({
        "status": "success",
        "message": f"Collection started for {platform} with query: {query}",
        "task_id": str(task.id)
    })

class SocialMediaPostViewSet(viewsets.ModelViewSet):
    queryset = SocialMediaPost.objects.all().order_by('-published_at')
    serializer_class = SocialMediaPostSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['platform', 'analysis__sentiment_label', 'analysis__is_crisis']
    search_fields = ['content', 'author']
    ordering_fields = ['published_at', 'likes_count', 'analysis__sentiment_score']

