from django.shortcuts import render,redirect,HttpResponse,get_object_or_404
from .models import Blog,Category
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator


    # home page [signed users can view the blogs created by other users]

def home(request):
    category = Category.objects.all()
    if request.user.is_authenticated:
        blogs = Blog.objects.exclude(author=request.user).order_by('-created_on')
    else:
        blogs = Blog.objects.all().order_by('-created_on')

    paginator = Paginator(blogs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request,'home.html',{'category':category, 'page_obj':page_obj})

    # create blog

@login_required(login_url = 'signin')
def create_blog(request):

    categories = Category.objects.all()

    if request.method == 'POST':
        category_id = request.POST.get('category')
        title = request.POST.get('title')
        content = request.POST.get('content')
        thumbnail_image = request.FILES.get('thumbnail_image')
        author = request.user

        if not category_id or not title or not content:
            messages.error(request, "Please fill in all required fields.")
            return render(request, 'create_blog.html', {'categories': categories})

        blog = Blog(category_id=category_id,title=title,content=content,thumbnail_image=thumbnail_image,author=author)
        blog.save()

        messages.success(request, "Blog created successfully!")
        return redirect('blogs')
    
    return render(request, 'create_blog.html', {'categories':categories})    

    # single blog view for non signedin users

def blog(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    return render(request, 'blog.html', {'blog':blog})


    # single blog view for signedin users

def blog_view(request, blog_id):
    blog = Blog.objects.get(id=blog_id,author=request.user)
    return render(request, 'blog_view.html', {'blog':blog})


    #update

@login_required(login_url = 'signin')
def update(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)

    if request.method == 'POST':
        category_id = request.POST.get('category')
        title = request.POST.get('title')
        content = request.POST.get('content')
        thumbnail_image = request.FILES.get('thumbnail_image')

        if category_id:
            try:
                category = Category.objects.get(id=category_id)
                blog.category = category
            except Category.DoesNotExist:
                return HttpResponse("Invalid category", status=400)

        blog.title = title
        blog.content = content

        if thumbnail_image:
            blog.thumbnail_image = thumbnail_image  # Only replace if new image uploaded

        blog.save()

        return HttpResponse("Updated successfully!")

    categories = Category.objects.all()
    return render(request, 'update.html', {
        'blog': blog,
        'categories': categories
    })

   
    #delete

@login_required(login_url = 'signin')
def delete(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    blog.delete()

   
    #all blogs created by signed user

def blogs(request):
    if request.user.is_authenticated:
        blogs = Blog.objects.filter(author=request.user).order_by('-created_on')

        paginator = Paginator(blogs,10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request,'blogs.html', {'blogs':blogs,'page_obj':page_obj })
    else:
        return redirect('signin')


    #filter by category

def category_filter(request, cat_id):
    category  = Category.objects.get(id=cat_id)
    blogs= Blog.objects.filter(category__id=cat_id).order_by('-created_on')
    if request.user.is_authenticated:
        blogs = blogs.exclude(author=request.user)
    
    paginator = Paginator(blogs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'category-filter.html',{'blogs':blogs,'category':category,'page_obj':page_obj})



   # search

def search(request):
    query = request.GET.get('q', '').strip()       
    products = []

    if query:                                   
        blogs = Blog.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(category__category__icontains=query) |
            Q(author__username__icontains=query)
           
        )       

        if request.user.is_authenticated:
            blogs=blogs.exclude(author=request.user)                    

        blogs = blogs.order_by('-created_on')


    return render(request, 'search.html', {'query': query,'blogs':blogs})
