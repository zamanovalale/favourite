from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q 
from .models import Category, Post, Author, Tag, Comment

def get_author(user):
    qs = Author.objects.filter(user=user)
    if qs.exists():
        return qs[0]
    return None

def homepage (request):
    categories = Category.objects.all()[0:3]
    featured = Post.objects.filter(featured=True)
    latest = Post.objects.order_by('-timestamp')[0:3]
    context= {
        'object_list': featured,
        'latest': latest,
        'categories':categories,
    }
    return render(request, 'homepage.html',context)


def post(request, slug):
    post = Post.objects.get(slug=slug)
    latest = Post.objects.order_by('-timestamp')[:3]

    if request.method == 'POST':
        if request.user.is_authenticated:
            content = request.POST.get('content')
            if content:
                Comment.objects.create(
                    post=post,
                    name=request.user.username,  # login olan istifadəçinin adı avtomatik düşür
                    body=content
                )
                return redirect('post', slug=slug)
        else:
            return redirect('login')

    comments = Comment.objects.filter(post=post)
    context = {
        'post': post,
        'latest': latest,
        'comments': comments,
    }
    return render(request, 'post.html', context)



def about (request):
    return render(request, 'about_page.html')

def search(request):
    queryset = Post.objects.all()
    query = request.GET.get('q')
    if query:
        queryset = queryset.filter(
            Q(title__icontains=query) |
            Q(overview__icontains=query)
        ).distinct()
    context = {
        'object_list': queryset
    }
    return render(request, 'search_bar.html', context)


def postlist (request,slug):
    category = Category.objects.get(slug = slug)
    posts = Post.objects.filter(categories__in=[category])

    context = {
        'posts': posts,
        'category': category,
    }
    return render(request, 'post_list.html', context)

def allposts(request):
    posts = Post.objects.order_by('-timestamp')

    context = {
        'posts': posts,
    }
    return render(request, 'all_posts.html', context)

def tags_list(request):
    tags = Tag.objects.all() 
    return render(request, 'posts/tags_list.html', {'tags': tags})

def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.user not in post.likes.all():
        post.likes.add(request.user)

    return redirect('post', slug=post.slug)

def favourite_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.user in post.favourites.all():
        post.favourites.remove(request.user)
    else:
        post.favourites.add(request.user)

    return redirect('post', slug=post.slug)

