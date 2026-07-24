from django.shortcuts import render
from . import services

def home(request):
    sidebar_categories = services.get_sidebar_categories()
    featured_article = services.get_featured_article()
    
    exclude_id = featured_article.id if featured_article else None
    recent_articles = services.get_recent_articles(exclude_id=exclude_id)
    
    context = {
        'sidebar_categories': sidebar_categories,
        'featured_article': featured_article,
        'recent_articles': recent_articles,
    }
    return render(request, 'blog/home.html', context)

from django.shortcuts import get_object_or_404

def article_detail(request, slug):
    article = get_object_or_404(services.Article, slug=slug, is_published=True)
    sidebar_categories = services.get_sidebar_categories()
    
    context = {
        'article': article,
        'sidebar_categories': sidebar_categories,
    }
    return render(request, 'blog/article_detail.html', context)
