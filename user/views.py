from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from user.models import User
from user.serializers import UserSerializer


class UserView(APIView):

    def post(self, request, *args, **kwargs):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request, *args, **kwargs):
        users = User.objects.all().order_by('-id')
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

class UserDPD(APIView):

    def get(self, request, pk):
        user = User.objects.filter(pk=pk).first()
        serializer = UserSerializer(user)
        return Response(serializer.data)

    def patch(self, request, pk):
        user = User.objects.filter(pk=pk).first()
        serializer = UserSerializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        user = User.objects.filter(pk=pk).first()
        if not user:
            return Response({"error": "User not found!"}, status=status.HTTP_404_NOT_FOUND)
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)