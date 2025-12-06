from rest_framework import serializers
from .models import SocialMediaPost, AnalysisResult

class AnalysisResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisResult
        fields = '__all__'

class SocialMediaPostSerializer(serializers.ModelSerializer):
    analysis = AnalysisResultSerializer(read_only=True)

    class Meta:
        model = SocialMediaPost
        fields = '__all__'
