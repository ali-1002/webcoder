import os
from rest_framework import serializers
from post.models import Category, Post
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ('id', "category",'title', 'description', 'image')

class PostGetSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source='category.name', read_only=True)
    image = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ('id', "category",'title', 'description', 'image')

    def get_image(self, obj):
        if obj.image:
            prefix = API_URL
            return f"{prefix}{obj.image.url}"
        return None


class LatestPostSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source='category.name', read_only=True)
    image = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ('id', 'title', 'description', 'image', 'category')

    def get_image(self, obj):
        if obj.image:
            prefix = API_URL
            return f"{prefix}{obj.image.url}"
        return None