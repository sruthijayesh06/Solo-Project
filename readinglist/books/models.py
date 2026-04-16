from django.db import models

class Book(models.Model):
    STATUS_CHOICES = [
        ('WTR', 'Want to Read'),
        ('RDG', 'Currently Reading'),
        ('FIN', 'Finished'),
    ]
    
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    status = models.CharField(max_length=3, choices=STATUS_CHOICES, default='WTR')
    rating = models.PositiveSmallIntegerField(null=True, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def save(self, *args, **kwargs):
        if self.status != 'FIN':
            self.rating = None
        super().save(*args, **kwargs)