from django.urls import path
from . import views
urlpatterns = [
    path('',views.home_view,name='home_page'),
    path('postBlog/',views.create_view,name = 'blog_create'),
    path('bloglist/',views.blog_list,name ='blog_list'),
    path('updateBlog/<int:blog_id>',views.update_view,name = 'update'),
    path('blogdetails/<int:blog_id>/',views.blog_details,name='blogdetails'),
    
]
