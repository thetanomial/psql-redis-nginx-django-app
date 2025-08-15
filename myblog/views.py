from django.shortcuts import render 
import logging 
import traceback
import sys

logger = logging.getLogger(__name__)

def custom_404(request, exception):
    # Print to console (will show in Docker logs)
    print(f"404 Error: {exception}")
    print(f"Exception type: {type(exception)}")
    print(f"Request path: {request.path}")
    
    # Also log it properly
    logger.error(f"404 Error - Path: {request.path}, Exception: {exception}")
    
    return render(request, '404.html', status=404)

def custom_500(request):
    # Get exception info
    exc_type, exc_value, exc_traceback = sys.exc_info()
    
    # Print to console (will show in Docker logs)
    print(f"500 Error: {exc_value}")
    print(f"Exception type: {exc_type}")
    print(f"Request path: {request.path}")
    print(f"Full traceback:")
    traceback.print_exc()
    
    # Log it properly
    logger.error(f"500 Error - Path: {request.path}, Exception: {exc_value}")
    logger.error(f"Full traceback: {traceback.format_exc()}")
    
    context = {
        'exception': str(exc_value) if exc_value else 'Unknown server error',
        'exception_type': exc_type.__name__ if exc_type else 'Unknown',
        'request_path': request.path,
    }
    
    return render(request, '500.html', context, status=500)