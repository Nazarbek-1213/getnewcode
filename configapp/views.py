from enum import verify
import random



from django.contrib.auth import authenticate, user_logged_in
from django.core.mail import send_mail

from rest_framework import status, permissions
from rest_framework.decorators import permission_classes
from rest_framework.exceptions import ValidationError
from rest_framework.generics import CreateAPIView, UpdateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import VerifyPassword

from configapp.serilaizers import *
from configapp.utility import check_email


class SignUpView(CreateAPIView):
    serializer_class = SignUpSerializers
    queryset =User

    def post(self,request):
        serializer=self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data={
            'status':status.HTTP_201_CREATED,
            'username':serializer.data['username'],
            'messege':'account has created'
        }
        return Response(data=data)

class LogInView(APIView):
    def post(self,request):
        password=request.data.get('password')
        username=request.data.get('username')
        user=authenticate(username=username, password=password)
        if user is None:
            raise ValidationError({'status':status.HTTP_400_BAD_REQUEST,'message': 'Username yoki password xato'})
        refresh=RefreshToken.for_user(user)
        data={
            'status':status.HTTP_200_OK,
            'refresh':str(refresh),
            'access':str(refresh.access_token),
            'messege':'siz tizimga kirsingiz'
        }
        return Response(data)

class LogOutView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self,request):
        refresh=self.request.data.get('refresh_token')
        refresh=RefreshToken(refresh)
        refresh.blacklist()
        data={
            'massege':'you have log outed from servise'

        }
        return Response(data)

class ProfileView(APIView):
    permission_classes=[permissions.IsAuthenticated]
    def get(self,request):
        user=self.request.user
        data={
             'xabar':'account yaratildi',
              'username':user.username,
               'first_name':user.first_name
         }
        return Response(data)


class ProfileUpdate(APIView):
    permission_classes=[permissions.IsAuthenticated]
    def patch(self,request):
     serializer=ProfileUpdateSerializers(instance=request.user, data=request.data, partial=True)
     if serializer.is_valid():
        serializer.save()
        data = {
         'xabar': 'account ozgartrildi',
         'username':serializer.data
         }
        return Response(data)
                              
     data = {
         'xabar': 'account ozgartrilmadi',

     }
     return Response(data)

class PasswordUpdateView(APIView):
    permission_classes=[permissions.IsAuthenticated]
    def patch(self,request):
        serializers=PasswordUpdateSerializers(instance=request.user, data=request.data,partial=True)
        if serializers.is_valid()  :
             serializers.save()
             data={
                 'info':'pasword have changed',
                 
             }
             return Response(data)
        return Response({
            'info':'falseness'

        })
class ForgotView(APIView):
    permission_classes=[permissions.AllowAny]
    def post(self,request):
        email=self.request.data.get('email')
        email=check_email(email)
        if email:
            user=User.objects.filter(email=email).first()
            if user is None:
                raise ValidationError('bunaqa email yoq')
            code=random.randint(1000,9999)

            VerifyPassword.objects.create(
                user=user,
                code=code
            )

            send_mail(
                subject='Reset Password Code',
                message=f'Sizning reset kodingiz: {code}',
                from_email='nazarbeksafarov895@gmail.com',  # settings.py bilan bir xil bo‘lishi kerak
                recipient_list=[user.email],
                fail_silently=False
            )

            data={
                'status':status.HTTP_200_OK,
                'messege':'kodingiz yuborildi'
            }
            return Response(data)
        return Response({
            'messege':'xatolik'
        })

class ResetView(APIView):
    def post(self,request):
        code=request.data.get('code')
        if not code:
            return Response({
                'messege':'kod kerak'
            })
        verify=VerifyPassword.objects.filter(code=code).first()
        if not verify:
            return Response({
                'mesege':'xatolik, kod mos emas'
            })
        new_password=request.data.get('new_password')
        user=verify.user
        user.set_password(new_password)
        user.save()
        return Response({
            'meesege':'ornatildi'
        })




















