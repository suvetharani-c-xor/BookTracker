 
from django.db import models
from django.conf import settings
 
 
class Book(models.Model):
 
    STATUS_CHOICES = [
        ('want_to_read', 'Want to Read'),
        ('reading', 'Currently Reading'),
        ('completed', 'Completed'),
    ]
 
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='books'
    )
 
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    notes = models.TextField(blank=True)
 
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='want_to_read'
    )
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    def __str__(self):
        return self.title
 
 
class Review(models.Model):
 
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
 
    book = models.OneToOneField(
        Book,
        on_delete=models.CASCADE,
        related_name='review'
    )
 
    rating = models.PositiveSmallIntegerField(
        choices=RATING_CHOICES
    )
 
    review_text = models.TextField()
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    def __str__(self):
        return f"{self.book.title} - {self.rating} Stars"

class BookActivity(models.Model):
 
    ACTION_CHOICES = [
        ('created', 'Book Created'),
        ('updated', 'Book Updated'),
        ('deleted', 'Book Deleted'),
    ]
 
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='book_activities'
    )
 
    book = models.ForeignKey(
        Book,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='activities'
    )
 
    book_title = models.CharField(max_length=200)
 
    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES
    )
 
    timestamp = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return f"{self.book_title} - {self.get_action_display()}"
 