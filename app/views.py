from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer



class UserSearchAPIView(APIView):
    def get(self,request):
        query = request.query_params.get("q","")
        users = User.objects.filter(name__icontains = query).select_related("aadhaar")
        serializer = UserSerializer(users,many = True)
        return Response(serializer.data,status=status.HTTP_200_OK)
