import uuid
from django.db import models
from services.models import Service


class ContactSubmission(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    full_name = models.CharField(max_length=120)
    email = models.EmailField(db_index=True)
    organization = models.CharField(max_length=200, blank=True)
    role_title = models.CharField(max_length=200, blank=True)
    service_interest = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='contact_submissions'
    )
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        db_index=True
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'contact_submissions'
        verbose_name = 'Contact Submission'
        verbose_name_plural = 'Contact Submissions'
        ordering = ['-submitted_at']

    def __str__(self):
        return f'{self.full_name} — {self.submitted_at.strftime("%Y-%m-%d")}'


class ConsultationRequest(models.Model):
    REQUESTER_TYPE_CHOICES = [
        ('individual', 'Individual'),
        ('organization', 'Organization'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    full_name = models.CharField(max_length=120)
    email = models.EmailField(db_index=True)
    organization = models.CharField(max_length=200, blank=True)
    requester_type = models.CharField(
        max_length=20,
        choices=REQUESTER_TYPE_CHOICES,
        default='individual',
        db_index=True
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='consultation_requests'
    )
    preferred_date = models.DateField(null=True, blank=True)
    calendly_event_id = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        db_index=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'consultation_requests'
        verbose_name = 'Consultation Request'
        verbose_name_plural = 'Consultation Requests'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} ({self.requester_type}) — {self.status}'