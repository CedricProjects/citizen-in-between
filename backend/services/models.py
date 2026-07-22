import uuid
from django.db import models


class ServiceCategory(models.Model):
    TYPE_CHOICES = [
        ('individual', 'Individual'),
        ('corporate', 'Corporate'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, db_index=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'service_categories'
        verbose_name = 'Service Category'
        verbose_name_plural = 'Service Categories'
        ordering = ['sort_order']

    def __str__(self):
        return self.name


class Service(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.CASCADE,
        related_name='services'
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price_from = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    price_to = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    price_label = models.CharField(max_length=100, blank=True, help_text="e.g. 'Custom Proposal'")
    duration_label = models.CharField(max_length=100, blank=True, help_text="e.g. '60-Minute Session'")
    features = models.JSONField(default=list, blank=True, help_text="List of bullet points")
    stripe_price_id = models.CharField(max_length=100, blank=True, help_text="Stripe price ID — price_xxx")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'services'
        verbose_name = 'Service'
        verbose_name_plural = 'Services'
        ordering = ['sort_order']

    def __str__(self):
        return self.title

    @property
    def display_price(self):
        if self.price_label:
            return self.price_label
        if self.price_from and self.price_to:
            return f'${self.price_from} – ${self.price_to}'
        if self.price_from:
            return f'Starting at ${self.price_from}'
        return 'Contact us'


class StripeCustomer(models.Model):
    CUSTOMER_TYPE_CHOICES = [
        ('individual', 'Individual'),
        ('corporate', 'Corporate'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=120)
    organization = models.CharField(max_length=200, blank=True)
    stripe_customer_id = models.CharField(max_length=100, unique=True, help_text="Stripe cus_xxx")
    customer_type = models.CharField(max_length=20, choices=CUSTOMER_TYPE_CHOICES, db_index=True)
    is_returning = models.BooleanField(default=False, db_index=True)
    total_spent = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'stripe_customers'
        verbose_name = 'Stripe Customer'
        verbose_name_plural = 'Stripe Customers'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} ({self.email})'


class Payment(models.Model):
    PAYMENT_TYPE_CHOICES = [
        ('one_time', 'One Time'),
        ('package', 'Package'),
        ('invoice', 'Invoice'),
        ('subscription', 'Subscription'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    customer = models.ForeignKey(
        StripeCustomer,
        on_delete=models.CASCADE,
        related_name='payments'
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        related_name='payments'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='usd')
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES, db_index=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    stripe_session_id = models.CharField(max_length=200, blank=True, help_text="cs_xxx")
    stripe_payment_intent = models.CharField(max_length=200, blank=True, help_text="pi_xxx")
    stripe_invoice_id = models.CharField(max_length=200, blank=True, help_text="in_xxx")
    stripe_subscription_id = models.CharField(max_length=200, blank=True, help_text="sub_xxx")
    receipt_url = models.URLField(blank=True, null=True)
    description = models.TextField(blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'payments'
        verbose_name = 'Payment'
        verbose_name_plural = 'Payments'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.customer.full_name} — ${self.amount} ({self.status})'


class Subscription(models.Model):
    PLAN_CHOICES = [
        ('4_session', '4-Session Package'),
        ('6_session', '6-Session Package'),
        ('12_session', '12-Session Package'),
    ]
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('cancelled', 'Cancelled'),
        ('past_due', 'Past Due'),
    ]
    BILLING_CHOICES = [
        ('monthly', 'Monthly'),
        ('one_time', 'One Time'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    customer = models.ForeignKey(
        StripeCustomer,
        on_delete=models.CASCADE,
        related_name='subscriptions'
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        related_name='subscriptions'
    )
    stripe_subscription_id = models.CharField(max_length=200, unique=True, help_text="sub_xxx")
    stripe_price_id = models.CharField(max_length=200, help_text="price_xxx")
    plan = models.CharField(max_length=20, choices=PLAN_CHOICES, db_index=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', db_index=True)
    billing_cycle = models.CharField(max_length=20, choices=BILLING_CHOICES, default='monthly')
    sessions_total = models.PositiveIntegerField()
    sessions_used = models.PositiveIntegerField(default=0)
    amount_per_cycle = models.DecimalField(max_digits=10, decimal_places=2)
    current_period_start = models.DateTimeField(null=True, blank=True)
    current_period_end = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'subscriptions'
        verbose_name = 'Subscription'
        verbose_name_plural = 'Subscriptions'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.customer.full_name} — {self.get_plan_display()}'

    @property
    def sessions_remaining(self):
        return self.sessions_total - self.sessions_used