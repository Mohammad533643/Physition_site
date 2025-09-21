from rest_framework import serializers
from .models import Doctors
from django.contrib.auth import get_user_model

User = get_user_model()


class Doctors_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Doctors
        fields = "__all__"


class User_serializer(serializers.ModelSerializer):
    Doctor = Doctors_Serializer(read_only=True, many=True)

    class Meta:
        model = User
        fields = "__all__"
