from django.shortcuts import render
from SessionApp.models import Session
from rest_framework import viewsets
from .serializers import SessionSrerializer

class SessionViewSet(viewsets.ModelViewSet):
    queryset=Session.objects.all()
    serializer_class=SessionSrerializer

