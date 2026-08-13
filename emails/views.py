from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

from emails.models import Email
from emails.serializers import EmailSerializer


class Emails(APIView):

    def post(self, request):
        serializer = EmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request):
        emails = Email.objects.all().order_by('-id')
        serializer = EmailSerializer(emails, many=True)
        return Response(serializer.data)

class EmailsDPD(APIView):

    def get(self, request, pk):
        email = Email.objects.filter(pk=pk).first()
        serializer = EmailSerializer(email)
        return Response(serializer.data)

    def patch(self, request, pk):
        email = Email.objects.filter(pk=pk).first()
        serializer = EmailSerializer(email, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        email = Email.objects.filter(pk=pk).first()
        if not email:
            return Response({"error": "Email not found!"}, status=status.HTTP_404_NOT_FOUND)
        email.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
