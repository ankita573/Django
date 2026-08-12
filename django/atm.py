def ATM(withdrawal_amount, balance):
    if withdrawal_amount % 100 != 0:
        return "Withdrawal amount must be a multiple of 100."
    if withdrawal_amount > balance:
        return "Insufficient balance."
    if balance - withdrawal_amount < 500:
        return "Minimum balance of 500 must be maintained."
    
    balance -= withdrawal_amount
    return f"Withdrawal successful. New balance: {balance}"
print(ATM(150, 1000))
print(ATM(300, 100))
print(ATM(300, 1000))
print(ATM(300, 500))
