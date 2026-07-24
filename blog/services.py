from .models import Category, Article

def get_sidebar_categories():
    """
    Returns a dictionary of categories split by 'is_primary' 
    to easily populate the 'Discover' and 'Key Topics' sidebar sections.
    """
    categories = Category.objects.all()
    return {
        'primary': categories.filter(is_primary=True),
        'secondary': categories.filter(is_primary=False)
    }

def get_featured_article():
    """Returns the most recent featured, published article."""
    return Article.objects.filter(is_published=True, is_featured=True).first()

def get_recent_articles(exclude_id=None, limit=4):
    """Returns a list of recent published articles, optionally excluding the featured one."""
    qs = Article.objects.filter(is_published=True)
    if exclude_id:
        qs = qs.exclude(id=exclude_id)
    return qs[:limit]
