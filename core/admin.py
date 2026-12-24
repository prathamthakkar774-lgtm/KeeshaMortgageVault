from django.contrib import admin

from core.models import Customer,MortgageLoan,MortgagePayment

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')


@admin.register(MortgageLoan)
class MortgageLoanAdmin(admin.ModelAdmin):
    list_display = ('loan_number', 'customer', 'loan_amount', 'interest_rate', 'calculate_emi', 'total_payable', 'total_payment_received', 'outstanding_amount','payment_status','status')
    readonly_fields = ('calculate_emi', 'total_payable')
    list_filter = ('status',)
    search_fields = ('loan_number', 'customer__name')

    @admin.display(description='Total Payment Received')
    def total_payment_received(self, obj):
        return sum(payment.amount for payment in obj.payments.all())

    @admin.display(description='Outstanding Amount')
    def outstanding_amount(self, obj):
        return obj.loan_amount - sum(
            payment.amount for payment in obj.payments.all())

    @admin.display(description='Payment Status')
    def payment_status(self, obj):
        total_paid = sum(
            payment.amount for payment in obj.payments.all()
        )

        if total_paid == 0:
            return 'Unpaid'
        elif total_paid < obj.loan_amount:
            return 'Partial'
        else:
            return 'Paid'

@admin.register(MortgagePayment)
class MortgagePaymentAdmin(admin.ModelAdmin):
    list_display = ('loan', 'payment_date', 'amount', 'payment_method')
    list_filter = ('payment_method', 'payment_date')
    search_fields = ('loan__loan_number', 'reference_number')

