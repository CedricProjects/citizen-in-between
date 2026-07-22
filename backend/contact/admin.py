from django.contrib import admin
from .models import ContactSubmission, ConsultationRequest


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'organization', 'service_interest', 'status', 'submitted_at']
    list_filter = ['status']
    search_fields = ['full_name', 'email', 'organization']
    readonly_fields = ['ip_address', 'submitted_at']
    list_editable = ['status']
    fieldsets = (
        ('Contact Info', {
            'fields': ('full_name', 'email', 'organization', 'role_title')
        }),
        ('Inquiry', {
            'fields': ('service_interest', 'message')
        }),
        ('Status', {
            'fields': ('status', 'ip_address', 'submitted_at')
        }),
    )


@admin.register(ConsultationRequest)
class ConsultationRequestAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'requester_type', 'service', 'status', 'preferred_date', 'created_at']
    list_filter = ['requester_type', 'status']
    search_fields = ['full_name', 'email', 'organization']
    readonly_fields = ['calendly_event_id', 'created_at']
    list_editable = ['status']
    fieldsets = (
        ('Requester Info', {
            'fields': ('full_name', 'email', 'organization', 'requester_type')
        }),
        ('Request Details', {
            'fields': ('service', 'preferred_date', 'notes')
        }),
        ('Booking', {
            'fields': ('status', 'calendly_event_id', 'created_at')
        }),
    )