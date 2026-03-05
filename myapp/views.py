from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Movie, Category

def home_page(request):
    """Asosiy sahifa logikasi"""
    # 1. Hero Banner uchun asosiy tanlangan kinoni olish
    featured_movie = Movie.objects.filter(is_featured=True).first()
    if not featured_movie:
        featured_movie = Movie.objects.first()

    # 2. Trenddagi kinolar (Glassmorphism slider uchun)
    trending_movies = Movie.objects.filter(is_trending=True)[:10]

    # 3. Barcha kategoriyalarni olish
    categories = Category.objects.all()

    # 4. Qidiruv va Filtrlash tizimi
    query = request.GET.get('q')
    category_slug = request.GET.get('category')
    
    movies = Movie.objects.all()

    if query:
        movies = movies.filter(
            Q(title__icontains=query) | 
            Q(description__icontains=query) |
            Q(original_title__icontains=query)
        )
    
    if category_slug:
        movies = movies.filter(category__slug=category_slug)

    context = {
        'featured_movie': featured_movie,
        'trending_movies': trending_movies,
        'categories': categories,
        'movies': movies,
        'query': query,
    }
    return render(request, 'home.html', context)

def movie_detail(request, pk):
    """Kino ko'rish sahifasi"""
    movie = get_object_or_404(Movie, pk=pk)
    
    # Ko'rishlar sonini oshirish
    movie.views_count += 1
    movie.save()

    # O'xshash kinolarni topish (Janr bo'yicha)
    related_movies = Movie.objects.filter(category=movie.category).exclude(id=movie.id)[:6]

    context = {
        'movie': movie,
        'related_movies': related_movies,
    }
    return render(request, 'movie_detail.html', context)

def search_ajax(request):
    """Jonli qidiruv (Live Search) uchun API (ixtiyoriy)"""
    query = request.GET.get('q', '')
    results = Movie.objects.filter(title__icontains=query)[:5]
    # Bu yerda JSON qaytarish mumkin, hozircha oddiy struktura
    return render(request, 'partials/search_results.html', {'results': results})