import uuid
from django.db import models
from content.models import Resource


class NewsletterSubscriber(models.Model):
    SOURCE_CHOICES = [
        ('footer', 'Footer'),
        ('resource', 'Resource Download'),
        ('popup', 'Popup'),
        ('manual', 'Manual'),
    ]
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('unsubscribed', 'Unsubscribed'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=120, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        db_index=True
    )
    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        default='footer'
    )
    mailchimp_id = models.CharField(max_length=200, blank=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    unsubscribed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'newsletter_subscribers'
        verbose_name = 'Newsletter Subscriber'
        verbose_name_plural = 'Newsletter Subscribers'
        ordering = ['-subscribed_at']

    def __str__(self):
        return f'{self.email} ({self.status})'


class ResourceDownload(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE,
        related_name='downloads'
    )
    email = models.EmailField(db_index=True)
    full_name = models.CharField(max_length=120, blank=True)
    organization = models.CharField(max_length=200, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    downloaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'resource_downloads'
        verbose_name = 'Resource Download'
        verbose_name_plural = 'Resource Downloads'
        ordering = ['-downloaded_at']

    def __str__(self):
        return f'{self.email} — {self.resource.title}'