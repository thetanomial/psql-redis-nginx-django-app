

from django.urls import path
from blog.views import BlogPostListCreateView,BlogPostDetailView
urlpatterns = [
    path('posts/', BlogPostListCreateView.as_view(),name="blog-list-create"),
    path('posts/<int:pk>', BlogPostDetailView.as_view(),name="blog-detail")
    
]
