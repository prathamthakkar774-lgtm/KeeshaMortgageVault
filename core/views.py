from django.shortcuts import render
from core.models import MortgagePayment


def Home(request):
    return render(request,'core/home.html')

def payment_history(request):
    search_query = request.GET.get('search', '')
    selected_date = request.GET.get('date', '')

    payments = MortgagePayment.objects.select_related(
        'loan', 'loan__customer'
    ).order_by('-payment_date')

    if search_query:
        payments = payments.filter(
            loan__loan_number__icontains=search_query
        ) | payments.filter(
            loan__customer__name__icontains=search_query
        )

    if selected_date:
        payments = payments.filter(payment_date=selected_date)

    total_payments = payments.count()
    total_amount = sum(payment.amount for payment in payments)

    return render(request, 'core/payment_history.html', {
        'payments': payments,
        'total_payments': total_payments,
        'total_amount': total_amount
    })