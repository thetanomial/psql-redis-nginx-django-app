from django.shortcuts import render

# Create your views here.
from blog.serializers import BlogPostSerializer
from rest_framework import generics 
from blog.models import BlogPost

class BlogPostListCreateView(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

class BlogPostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

