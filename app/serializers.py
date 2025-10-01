
from rest_framework import serializers
from .models import User, Aadhaar


class AadharSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aadhaar
        fields=["aadhaar_number"]


class UserSerializer(serializers.ModelSerializer):
    aadhaar = AadharSerializer(read_only = True)

    class Meta:
        model =User
        fields = ["id","name","aadhaar"]
