from ftplib import parse227

from django.contrib.auth import user_logged_in
from django.contrib.auth.models import User
from rest_framework import serializers, status
from rest_framework.response import Response

from configapp import models


class SignUpSerializers(serializers.ModelSerializer):
    confirm_password=serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=['username','password','first_name','confirm_password', 'email']


    def validate(self,attrs):
        pas=attrs.get('password')
        pas2=attrs.get('confirm_password')
        if pas!=pas2:
             raise serializers.ValidationError({
                    "confirm_password": "Parollar bir xil bo‘lishi kerak"
                })

        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = User.objects.create_user(**validated_data)
        return user

class ProfileUpdateSerializers(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','first_name']


class PasswordUpdateSerializers(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['password']
        old_password=serializers.CharField(write_only=True)
        confirm_password=serializers.CharField(write_only=True)
        new_password=serializers.CharField(write_only=True)

        def __init__(self):
            self.context = None

        def validate(self, attrs):
            user = self.context['request'].user
            if not user.check_password(attrs['current_password']):
                raise serializers.ValidationError({"current_password": "Eski parol noto‘g‘ri"})
            if attrs['new_password'] != attrs['confirm_password']:
                raise serializers.ValidationError({"confirm_password": "Parollar mos emas"})
            return attrs

        def update(self, instance, validated_data):
            instance.set_password(validated_data['new_password'])
            instance.save()
            return instance





