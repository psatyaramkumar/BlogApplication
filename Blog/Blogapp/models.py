from django.db import models

# Create your models here.
class Blog(models.Model):
    blog_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="media/")
    subtitle = models.CharField(max_length=100)
    description = models.TextField(max_length=10000)
    pub_date = models.DateField()
    total_rating = models.IntegerField()
    publisher_name = models.CharField(max_length=100)
    
    
