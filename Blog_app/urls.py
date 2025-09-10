from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_blog, name='create'),
    path('update/<int:blog_id>', views.update, name='update'),
    path('blog/<int:blog_id>', views.blog, name='blog'),
    path('delete/<int:blog_id>', views.delete, name='delete'),
    path('blogs', views.blogs, name='blogs'),
    path('category-filter/<int:cat_id>', views.category_filter, name='category_filter'),
    path('search', views.search, name='search'),
    path('blog_view/<int:blog_id>',views.blog_view, name='blog_view')

]