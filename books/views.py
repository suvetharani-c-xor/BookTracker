 
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Count
from django.core.cache import cache
from django.http import JsonResponse

from .forms import SignUpForm, BookForm, ReviewForm
from .models import Book, Review, BookActivity
 
 
def home(request):
    return render(request, 'books/home.html')
 
 
def signup(request):
 
    if request.method == 'POST':
        form = SignUpForm(request.POST)
 
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Your account was created successfully!')
            return redirect('book_list')
 
    else:
        form = SignUpForm()
 
    return render(request, 'registration/signup.html', {
        'form': form
    })
 
 
@login_required
def book_list(request):
 
    books = Book.objects.filter(user=request.user).order_by('-created_at')
 
    return render(request, 'books/book_list.html', {
        'books': books
    })
 
 
@login_required
def book_detail(request, pk):
    book = get_object_or_404(
        Book,
        pk=pk,
        user=request.user
    )
 
    review = Review.objects.filter(book=book).first()
 
    return render(request, 'books/book_detail.html', {
        'book': book,
        'review': review
    })
 
 
 
@login_required
def book_create(request):
 
    if request.method == 'POST':
        form = BookForm(request.POST)
 
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
 
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')
 
    else:
        form = BookForm()
 
    return render(request, 'books/book_form.html', {
        'form': form,
        'page_title': 'Add a New Book'
    })
 
 
@login_required
def book_update(request, pk):
 
    book = get_object_or_404(
        Book,
        pk=pk,
        user=request.user
    )
 
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
 
        if form.is_valid():
            form.save()
 
            messages.success(request, 'Book updated successfully!')
            return redirect('book_detail', pk=book.pk)
 
    else:
        form = BookForm(instance=book)
 
    return render(request, 'books/book_form.html', {
        'form': form,
        'page_title': 'Edit Book'
    })
 
 
@login_required
@require_POST
def book_delete(request, pk):
 
    book = get_object_or_404(
        Book,
        pk=pk,
        user=request.user
    )
 
    book.delete()
 
    messages.success(request, 'Book deleted successfully!')
    return redirect('book_list')


 
@login_required
def dashboard(request):
 
    cache_key = f'dashboard_summary_user_{request.user.id}'
 
    # Try to get the summary from Redis
    summary = cache.get(cache_key)
 
    # If no cached summary exists, calculate it
    if summary is None:
 
        user_books = Book.objects.filter(user=request.user)
 
        summary = {
            'total_books': user_books.count(),
            'want_to_read': user_books.filter(
                status='want_to_read'
            ).count(),
            'currently_reading': user_books.filter(
                status='reading'
            ).count(),
            'completed': user_books.filter(
                status='completed'
            ).count(),
        }
 
        # Store the summary in Redis for 5 minutes
        cache.set(cache_key, summary, timeout=300)
 
    # Fetch recent books separately
    recent_books = Book.objects.filter(
        user=request.user
    ).order_by('-created_at')[:5]

    recent_activities = BookActivity.objects.filter(
        user=request.user
    ).order_by('-timestamp')[:5]
 
 
    context = {
        **summary,
        'recent_books': recent_books,
        'recent_activities': recent_activities,
    }
 
    return render(request, 'books/dashboard.html', context)


@login_required
def book_review(request, pk):
    book = get_object_or_404(
        Book,
        pk=pk,
        user=request.user
    )
 
    # Reviews are allowed only for completed books.
    if book.status != 'completed':
        messages.error(
            request,
            'You can review a book only after marking it as completed.'
        )
        return redirect('book_detail', pk=book.pk)
 
    # Check whether this book already has a review.
    existing_review = Review.objects.filter(book=book).first()
 
    if request.method == 'POST':
        form = ReviewForm(
            request.POST,
            instance=existing_review
        )
 
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.save()
 
            messages.success(
                request,
                'Your review has been saved successfully!'
            )
            return redirect('book_detail', pk=book.pk)
 
    else:
        form = ReviewForm(instance=existing_review)
 
    return render(request, 'books/review_form.html', {
        'form': form,
        'book': book,
        'page_title': 'Edit Review' if existing_review else 'Write a Review'
    })

@login_required
def book_summary_api(request):
 
    cache_key = f'dashboard_summary_user_{request.user.id}'
 
    summary = cache.get(cache_key)
 
    if summary is None:
 
        user_books = Book.objects.filter(user=request.user)
 
        summary = {
            'total_books': user_books.count(),
            'want_to_read': user_books.filter(
                status='want_to_read'
            ).count(),
            'currently_reading': user_books.filter(
                status='reading'
            ).count(),
            'completed': user_books.filter(
                status='completed'
            ).count(),
        }
 
        cache.set(cache_key, summary, timeout=300)
 
    return JsonResponse(summary)
 