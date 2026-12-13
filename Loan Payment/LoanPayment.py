#LoanPayment



"""This program will find the monthly payment of a loan after receiving the 
loan amount, interest rate, and amount of years. It will tell the user the
remaining balance, pricipal, and interest after each month."""

def monthly_payment(loan_amount, interest_rate, amount_years):
    payment= (loan_amount * (interest_rate / 12)) / (1 - (1 + (interest_rate / 12)) ** (-12 * amount_years))
    return payment
def interest():
        1/12 * interest_rate * loan_balance

loan_amount = float(input("Enter the loan amount:"))
interest_rate = float(input("Enter annual rate as a decimal:"))
amount_years = float(input("Enter the number of years of the loan:"))

monthly_payment = monthly_payment(loan_amount, interest_rate, amount_years)
print(f"The monthly payment will be ${monthly_payment:.2f}")

total_payments = monthly_payment * 12 * amount_years
print(f"The total payments over 30 years will be ${total_payments:.2f}")

total_interest = total_payments - loan_amount
print(f"The total interest paid over 30 years will be ${total_interest: .2f}")

loan_balance = loan_amount

counter = 0

print("Loan Amorization Table:")
print("Month \t Interest payment \t Pricipal payment \t Remaining Balance")

while counter < amount_years * 12:
    
    counter += 1
    
    
    
    
    monthly_interest = loan_amount *interest_rate * 1/12
    
    pricipal = monthly_payment - monthly_interest
    
    loan_amount = loan_amount - pricipal
    
    
    
    print(f"{counter} \t\t ${monthly_interest: .2f} \t\t\t ${pricipal: .2f} \t\t\t ${loan_amount: .2f}")
    