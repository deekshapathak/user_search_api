
from django.urls import path
from .views import UserSearchAPIView

urlpatterns= [
    path("search-users/",UserSearchAPIView.as_view(),name = "search-user"),

]
