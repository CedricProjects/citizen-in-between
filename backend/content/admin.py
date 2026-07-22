from django.contrib import admin
from .models import Tag, BlogPost, Resource, PodcastEpisode


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'content_type', 'status', 'published_at']
    list_filter = ['content_type', 'status']
    search_fields = ['title', 'excerpt', 'body']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'author', 'content_type', 'excerpt', 'body', 'cover_image')
        }),
        ('Publishing', {
            'fields': ('status', 'published_at', 'tags')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'requires_email', 'download_count', 'is_active']
    list_filter = ['resource_type', 'requires_email', 'is_active']
    search_fields = ['title', 'description']
    readonly_fields = ['download_count', 'created_at']


@admin.register(PodcastEpisode)
class PodcastEpisodeAdmin(admin.ModelAdmin):
    list_display = ['episode_number', 'title', 'guest_name', 'status', 'published_at']
    list_filter = ['status']
    search_fields = ['title', 'description', 'guest_name']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Episode', {
            'fields': ('episode_number', 'title', 'slug', 'description', 'audio_url', 'cover_image', 'duration_seconds')
        }),
        ('Guest', {
            'fields': ('guest_name', 'guest_title')
        }),
        ('Publishing', {
            'fields': ('status', 'published_at', 'tags')
        }),
        ('Transcript', {
            'fields': ('transcript',),
            'classes': ('collapse',)
        }),
    )