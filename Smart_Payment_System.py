from abc import ABC, abstractmethod

# Abstract Base Class
class Payment(ABC):
    def __init__(self, user_name):
        self.user_name = user_name
        self.original_amount = 0
        self.final_amount = 0

    @abstractmethod
    def pay(self, amount):
        pass

    def generate_receipt(self):
        print("\n----- PAYMENT RECEIPT -----")
        print(f"User: {self.user_name}")
        print(f"Original Amount: ₹{self.original_amount:.2f}")
        print(f"Final Amount Paid: ₹{self.final_amount:.2f}")
        print("---------------------------")


# Credit Card Payment
class CreditCardPayment(Payment):
    def pay(self, amount):
        self.original_amount = amount

        gateway_fee = 0.02 * amount
        gst = 0.18 * gateway_fee

        self.final_amount = amount + gateway_fee + gst

        print("Processing Credit Card Payment...")
        self.generate_receipt()


# UPI Payment
class UPIPayment(Payment):
    def pay(self, amount):
        self.original_amount = amount

        cashback = 50 if amount > 1000 else 0
        self.final_amount = amount - cashback

        print("Processing UPI Payment...")
        if cashback:
            print(f"Cashback Applied: ₹{cashback}")
        self.generate_receipt()


# PayPal Payment
class PayPalPayment(Payment):
    def pay(self, amount):
        self.original_amount = amount

        international_fee = 0.03 * amount
        conversion_fee = 20

        self.final_amount = amount + international_fee + conversion_fee

        print("Processing PayPal Payment...")
        self.generate_receipt()


# Wallet Payment
class WalletPayment(Payment):
    def __init__(self, user_name, balance):
        super().__init__(user_name)
        self.balance = balance

    def pay(self, amount):
        self.original_amount = amount

        print("Processing Wallet Payment...")

        if amount > self.balance:
            print("Transaction Failed: Insufficient Balance")
            print(f"Available Balance: ₹{self.balance:.2f}")
            return

        self.balance -= amount
        self.final_amount = amount

        self.generate_receipt()
        print(f"Remaining Wallet Balance: ₹{self.balance:.2f}")


# Polymorphic Function
def process_payment(payment, amount):
    payment.pay(amount)


# -------------------------
# MAIN DRIVER CODE
# -------------------------

# Creating objects
cc = CreditCardPayment("Devanshi")
upi = UPIPayment("Devanshi")
paypal = PayPalPayment("Devanshi")
wallet = WalletPayment("Devanshi", balance=1500)

# Processing payments
process_payment(cc, 2000)
process_payment(upi, 1200)
process_payment(upi, 800)
process_payment(paypal, 3000)
process_payment(wallet, 1000)
process_payment(wallet, 600)   # Should fail due to low balance