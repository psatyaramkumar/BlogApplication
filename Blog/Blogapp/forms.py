# from django.forms import forms
# from . models import *
# class BlogForm(forms.Form):
#     class Meta:
#         model = Blog
#         fields = "__all__"
#         labels = {
#             'blog_id':'Blog Id',
#             'title':'Title Name',
#             'image':'Course Image',
#             'subtitle':'Course Subtitle',
#             'description':'Course Description',
#             'pub_date':'Course Publition Date',
#             'total_rating':'Rating',
#             'instructor_name':'Name Of Instructor'
            
#         }
#         widgets = {
#             'blog_id':forms.IntegerField(attrs={'placeholder':'Course ID','class':'form-control'}),
#             'title':forms.CharField(attrs={'placeholder':'Name Of Course','class':'form-control'}),
#             'image':forms.ImageField(attrs={'placeholder':'Image Of Course','class':'form-control'}),
#             'subtitle':forms.CharField(attrs={'placeholder':'Enter subtitle','class':'form-control'}),
#             'description':forms.TextField(attrs={'placeholder':'Name Of Course','class':'form-control'}),
#             'pub_date':forms.DateField(attrs={'placeholder':'Date DD/MM/YYYY','class':'form-control'}),
#             'total_rating':forms.IntegerField(attrs={'placeholder':'No Of Enrollments','class':'form-control'}),
#             'instructor_name':forms.CharField(attrs={'placeholder':'Name Of Instructor','class':'form-control'})
            
            
#         }



from django import forms
from .models import Blog

class BlogForm(forms.ModelForm):  # Use ModelForm for model-backed forms
    class Meta:
        model = Blog
        fields = "__all__"  # Include all fields from the model
        labels = {
            'blog_id': 'Blog Id',
            'title': 'Title Name',
            'image': 'Course Image',
            'subtitle': 'Course Subtitle',
            'description': 'Course Description',
            'pub_date': 'Course Publication Date',
            'total_rating': 'Rating',
            'publisher_name': 'Name Of Publisher',
        }
        widgets = {
            'blog_id': forms.NumberInput(attrs={
                'placeholder': 'Course ID',
                'class': 'form-control',
            }),
            'title': forms.TextInput(attrs={
                'placeholder': 'Name Of Course',
                'class': 'form-control',
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
            'subtitle': forms.TextInput(attrs={
                'placeholder': 'Enter subtitle',
                'class': 'form-control',
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Course Description',
                'class': 'form-control',
            }),
            'pub_date': forms.DateInput(attrs={
                'placeholder': 'Date (DD/MM/YYYY)',
                'class': 'form-control',
                'type': 'date',
            }),
            'total_rating': forms.NumberInput(attrs={
                'placeholder': 'Rating',
                'class': 'form-control',
            }),
            'instructor_name': forms.TextInput(attrs={
                'placeholder': 'Name Of Publisher',
                'class': 'form-control',
            }),
        }
