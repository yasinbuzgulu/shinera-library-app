from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpResponse
from .models import Book, Genre, BookImage
from django.db.models import Q

from django.contrib.auth.decorators import login_required

def is_htmx(request):
    return request.headers.get('HX-Request') == 'true'

@login_required
def book_list(request):
    books = Book.objects.all().select_related('genre').prefetch_related('images')
    if is_htmx(request):
        return render(request, 'library/partials/book_list.html', {'books': books})
    return render(request, 'library/book_list.html', {'books': books})

@login_required
def search(request):
    if is_htmx(request) and not request.GET.get('q') and request.GET:
        # Avoid showing results for empty q if they were searching
        pass
    if is_htmx(request):
        return render(request, 'library/partials/search.html')
    return render(request, 'library/search.html')

@login_required
def search_results(request):
    query = request.GET.get('q', '')
    books = []
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | 
            Q(author__icontains=query) | 
            Q(isbn__icontains=query)
        ).select_related('genre').prefetch_related('images')
    
    return render(request, 'library/partials/book_list.html', {'books': books})

@login_required
def profile(request):
    # Dummy context since users aren't fully populated per tenant in this snippet
    context = {
        'book_count': Book.objects.count(),
        'reading_count': Book.objects.filter(status='IL').count(), # simplification
    }
    if is_htmx(request):
        return render(request, 'library/partials/profile.html', context)
    return render(request, 'library/profile.html', context)

import requests
from django.core.files.base import ContentFile
from django.http import JsonResponse

@login_required
def fetch_isbn(request):
    isbn = request.GET.get('isbn')
    if not isbn:
        return JsonResponse({'error': 'No ISBN provided'}, status=400)
    
    url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}"
    response = requests.get(url)
    data = response.json()
    
    if 'items' not in data:
        return JsonResponse({'error': 'Book not found'}, status=404)
        
    volume_info = data['items'][0]['volumeInfo']
    
    return JsonResponse({
        'title': volume_info.get('title', ''),
        'author': ', '.join(volume_info.get('authors', [])),
        'page_count': volume_info.get('pageCount', ''),
        'publisher': volume_info.get('publisher', ''),
        'thumbnail': volume_info.get('imageLinks', {}).get('thumbnail', '')
    })

@login_required
def add_book(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        isbn = request.POST.get('isbn', '')
        page_count = request.POST.get('page_count') or None
        publisher = request.POST.get('publisher', '')
        status = request.POST.get('status')
        condition = request.POST.get('condition')
        thumbnail_url = request.POST.get('thumbnail_url', '')
        
        book = Book.objects.create(
            title=title,
            author=author,
            isbn=isbn,
            page_count=page_count,
            publisher=publisher,
            status=status,
            condition=condition
        )
        
        if thumbnail_url:
            try:
                img_response = requests.get(thumbnail_url)
                if img_response.status_code == 200:
                    book_image = BookImage(book=book, caption='Cover image')
                    # Save the image content
                    book_image.image.save(f'cover_{book.id}.jpg', ContentFile(img_response.content), save=True)
            except Exception as e:
                pass # fail silently for image download
        
        books = Book.objects.all().select_related('genre').prefetch_related('images')
        return render(request, 'library/partials/book_list.html', {'books': books})
    
    return render(request, 'library/partials/add_book_modal.html')
