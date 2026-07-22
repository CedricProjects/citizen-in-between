from django.contrib import admin
from .models import NewsletterSubscriber, ResourceDownload


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ['email', 'full_name', 'status', 'source', 'subscribed_at']
    list_filter = ['status', 'source']
    search_fields = ['email', 'full_name']
    readonly_fields = ['mailchimp_id', 'subscribed_at', 'unsubscribed_at']
    list_editable = ['status']


@admin.register(ResourceDownload)
class ResourceDownloadAdmin(admin.ModelAdmin):
    list_display = ['email', 'full_name', 'organization', 'resource', 'downloaded_at']
    list_filter = ['resource']
    search_fields = ['email', 'full_name', 'organization']
    readonly_fields = ['ip_address', 'downloaded_at']