from django.contrib import admin
from .models import Blog

class BlogAdmin(admin.ModelAdmin):
    # Specify the fields to display in the admin list view
    list_display = ('blog_id', 'title', 'image', 'subtitle', 'pub_date', 
                    'total_rating', 'publisher_name')

    # Optionally, add filters, search, and ordering
    list_filter = ('pub_date', 'publisher_name')  # Add filters for better usability
    search_fields = ('title', 'subtitle', 'publisher_name')  # Add a search bar
    ordering = ('pub_date',)  # Default ordering by publication date

admin.site.register(Blog, BlogAdmin)
