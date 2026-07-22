from django.contrib import admin
from .models import ServiceCategory, Service, StripeCustomer, Payment, Subscription


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'sort_order']
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ['type']


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'display_price', 'is_featured', 'is_active', 'sort_order']
    list_filter = ['category', 'is_featured', 'is_active']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['is_featured', 'is_active', 'sort_order']


@admin.register(StripeCustomer)
class StripeCustomerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'customer_type', 'is_returning', 'total_spent', 'created_at']
    list_filter = ['customer_type', 'is_returning']
    search_fields = ['email', 'full_name', 'organization']
    readonly_fields = ['stripe_customer_id', 'total_spent', 'created_at']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['customer', 'service', 'amount', 'payment_type', 'status', 'paid_at']
    list_filter = ['payment_type', 'status']
    search_fields = ['customer__email', 'customer__full_name']
    readonly_fields = ['stripe_session_id', 'stripe_payment_intent', 'stripe_invoice_id', 'receipt_url', 'created_at']


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['customer', 'plan', 'status', 'sessions_total', 'sessions_used', 'billing_cycle', 'created_at']
    list_filter = ['plan', 'status', 'billing_cycle']
    search_fields = ['customer__email', 'customer__full_name']
    readonly_fields = ['stripe_subscription_id', 'stripe_price_id', 'created_at']