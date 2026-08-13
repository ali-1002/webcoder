from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from post.models import Category, Post
from post.serializers import CategorySerializer, PostSerializer, PostGetSerializer, LatestPostSerializer


class Categories(APIView):

    def post(self, request, *args, **kwargs):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request, *args, **kwargs):
        categories = Category.objects.all().order_by('-id')
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

class CategoryDPD(APIView):

    def get(self, request, pk):
        category = Category.objects.filter(pk=pk).first()
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    def patch(self, request, pk):
        category = Category.objects.filter(pk=pk).first()
        serializer = CategorySerializer(category, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        category = Category.objects.filter(pk=pk).first()
        if not category:
            return Response({"error": "Category not found!"}, status=status.HTTP_404_NOT_FOUND)
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class PostDPD(APIView):

    def get(self, request, pk):
        post = Post.objects.filter(pk=pk).first()
        serializer = PostGetSerializer(post)
        return Response(serializer.data)

    def patch(self, request, pk):
        post = Post.objects.filter(pk=pk).first()
        serializer = PostSerializer(post, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        post = Post.objects.filter(pk=pk).first()
        if not post:
            return Response({"error": "Post not found!"}, status=status.HTTP_404_NOT_FOUND)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class Posts(APIView):
    def post(self, request, *args, **kwargs):
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request, *args, **kwargs):
        posts = Post.objects.all().order_by('-id')
        serializer = PostGetSerializer(posts, many=True)
        return Response(serializer.data)


class LatestPosts(APIView):
    def get(self, request, *args, **kwargs):
        posts = Post.objects.filter().order_by('-id').first()
        serializer = PostGetSerializer(posts)
        return Response(serializer.data)
