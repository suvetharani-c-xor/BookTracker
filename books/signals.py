from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Book, BookActivity
 
 
@receiver(post_save, sender=Book)
def track_book_save(sender, instance, created, **kwargs):
 
    if created:
        action = 'created'
    else:
        action = 'updated'
 
    BookActivity.objects.create(
        user=instance.user,
        book=instance,
        book_title=instance.title,
        action=action
    )

    cache.delete(f'dashboard_summary_user_{instance.user.id}')  # Invalidate cache for the specific user
 
 
@receiver(pre_delete, sender=Book)
def track_book_delete(sender, instance, **kwargs):
 
    BookActivity.objects.create(
        user=instance.user,
        book=None,
        book_title=instance.title,
        action='deleted'
    )

    cache.delete(f'dashboard_summary_user_{instance.user.id}')  # Invalidate cache for the specific user
 