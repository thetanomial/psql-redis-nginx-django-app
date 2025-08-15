from django.core.management.base import BaseCommand
from blog.models import BlogPost

class Command(BaseCommand):
    help = 'Seed the database with sample blog posts'

    def handle(self, *args, **options):
        # Clear existing data (optional)
        BlogPost.objects.all().delete()
        
        # Create sample posts
        sample_posts = [
            {
                'title': 'Welcome to My Blog',
                'short_description': 'This is my first blog post where I introduce myself and share my journey into web development.'
            },
            {
                'title': 'Django Tips and Tricks',
                'short_description': 'Learn some useful Django techniques that will make your development process more efficient and enjoyable.'
            },
            {
                'title': 'Getting Started with Docker',
                'short_description': 'A comprehensive guide to containerizing your Django applications using Docker and docker-compose.'
            }
        ]
        
        for post_data in sample_posts:
            BlogPost.objects.create(**post_data)
            
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {len(sample_posts)} blog posts')
        )