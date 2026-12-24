from django.db import models

# Create your models here.
from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class MortgageLoan(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='mortgage_loans'
    )
    loan_number = models.CharField(max_length=50, unique=True)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    loan_term_months = models.PositiveIntegerField()
    start_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('ACTIVE', 'Active'),
            ('CLOSED', 'Closed'),
            ('PENDING', 'Pending'),
        ],
        default='PENDING'
    )

    def __str__(self):
        return self.loan_number

    def calculate_emi(self):
        monthly_rate = float(self.interest_rate) / 1200
        months = self.loan_term_months
        principal = float(self.loan_amount)

        if monthly_rate == 0:
            return round(principal / months, 2)

        emi = (
            principal * monthly_rate * (1 + monthly_rate) ** months
        ) / ((1 + monthly_rate) ** months - 1)

        return round(emi, 2)

    def total_payable(self):
        return round(self.calculate_emi() * self.loan_term_months, 2)

class MortgagePayment(models.Model):
    loan = models.ForeignKey(
        MortgageLoan,
        on_delete=models.CASCADE,
        related_name='payments'
    )
    payment_date = models.DateField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=50)
    reference_number = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.loan.loan_number} - {self.amount}"

# def calculate_emi(self):
#     monthly_rate = float(self.interest_rate) / 1200
#     months = self.loan_term_months
#     principal = float(self.loan_amount)

#     if monthly_rate == 0:
#         return round(principal / months, 2)

#     emi = (
#         principal * monthly_rate * (1 + monthly_rate) ** months
#     ) / ((1 + monthly_rate) ** months - 1)

#     return round(emi, 2)


# def total_payable(self):
#     return round(self.calculate_emi() * self.loan_term_months, 2)