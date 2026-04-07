# Smart-Payment-Processing-System_DevanshiGupta202501100700063
Smart Payment  Processing System using OOP in Python 

# Problem Statement
Design and implement a Smart Payment Processing System using Object-Oriented Programming (OOP) in Python.
The system should support multiple payment methods:
Credit Card
UPI
PayPal
Digital Wallet
Each payment method must:
Follow a common interface (pay(amount))
Implement its own logic to compute the final payable amount
Requirements:
Create an abstract base class Payment
Store user name
Declare abstract method pay(amount)
Implement generate_receipt() method
Implement derived classes:
CreditCardPayment
2% gateway fee + 18% GST on fee
UPIPayment
₹50 cashback if amount > ₹1000
PayPalPayment
3% fee + ₹20 fixed charge
WalletPayment
Deduct from balance, fail if insufficient
Implement a polymorphic function:
process_payment(payment, amount)

# Approach
1. Use Abstraction
Create an abstract class Payment using ABC
Define a common interface for all payment methods
2. Implement Inheritance
Create child classes:
CreditCardPayment
UPIPayment
PayPalPayment
WalletPayment
Override the pay() method in each class
3. Apply Polymorphism
Create a single function:
process_payment(payment, amount)

Pass different objects → behavior changes dynamically
4. Business Logic Handling
Each class handles:
Fee calculation
Cashback logic
Balance validation (wallet)
5. Receipt Generation
Common method generate_receipt() prints:
User name
Original amount
Final amount
# Sample Output
Processing Credit Card Payment...

----- PAYMENT RECEIPT -----
User: Devanshi
Original Amount: ₹2000.00
Final Amount Paid: ₹2047.20
---------------------------


Processing UPI Payment...
Cashback Applied: ₹50

----- PAYMENT RECEIPT -----
User: Devanshi
Original Amount: ₹1200.00
Final Amount Paid: ₹1150.00
---------------------------


Processing UPI Payment...

----- PAYMENT RECEIPT -----
User: Devanshi
Original Amount: ₹800.00
Final Amount Paid: ₹800.00
---------------------------


Processing PayPal Payment...

----- PAYMENT RECEIPT -----
User: Devanshi
Original Amount: ₹3000.00
Final Amount Paid: ₹3110.00
---------------------------


Processing Wallet Payment...

----- PAYMENT RECEIPT -----
User: Devanshi
Original Amount: ₹1000.00
Final Amount Paid: ₹1000.00
---------------------------
Remaining Wallet Balance: ₹500.00


Processing Wallet Payment...
Transaction Failed: Insufficient Balance
Available Balance: ₹500.00
