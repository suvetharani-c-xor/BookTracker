 
from django.contrib import admin
from .models import Book, Review, BookActivity
 
 
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
 
    list_display = (
        'id',
        'title',
        'author',
        'user',
        'status',
        'created_at'
    )
 
    list_filter = ('status', 'created_at')
 
    search_fields = (
        'title',
        'author',
        'user__username'
    )
 
    ordering = ('-created_at',)
 
 
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
 
    list_display = (
        'id',
        'book',
        'rating',
        'created_at'
    )
 
    list_filter = ('rating', 'created_at')
 
    search_fields = (
        'book__title',
        'review_text'
    )

@admin.register(BookActivity)
class BookActivityAdmin(admin.ModelAdmin):
 
    list_display = (
        'id',
        'user',
        'book_title',
        'action',
        'timestamp'
    )
 
    list_filter = (
        'action',
        'timestamp'
    )
 
    search_fields = (
        'user__username',
        'book_title'
    )
 
    ordering = ('-timestamp',)
 
    readonly_fields = (
        'user',
        'book',
        'book_title',
        'action',
        'timestamp'
    )
 