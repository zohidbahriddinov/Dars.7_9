from django.shortcuts import render,get_object_or_404
from drf_yasg.utils import swagger_auto_schema
from .serializers import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from rest_framework.views import *
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import *
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework import viewsets, permissions
import random
from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

class UserModelViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializers

class StudentAPIView(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(request_body=StudentSerializer)
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            student = serializer.save()
            return Response(StudentSerializer(student).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TecherAPIView(APIView):
    def get(self, request):
        techers = Techer.objects.all()
        serializer = TecherSerializer(techers, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=TecherSerializer)
    def post(self, request):
        serializer = TecherSerializer(data=request.data)
        if serializer.is_valid():
            techer = serializer.save()
            return Response(TecherSerializer(techer).data, status=201)
        return Response(serializer.errors, status=400)


# class SendEmailApi(APIView):
#     @swagger_auto_schema(request_body=SendEmail)
#     def post(self , request):
#         subject = "Salom men"

#         massage = request.data['text']
#         email = request.data['email']

#         email_from = settings.EMAIL_HOST_USER
#         recipient_list = [f'{email}']

#         send_mail(subject , massage , email_from , recipient_list)

#         return Response(data = {f'{email}' : 'yuborildi'})