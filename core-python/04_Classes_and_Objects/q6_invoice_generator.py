# Problem 6: Invoice Generator
# Class that generates formatted invoice strings.

class Invoice:
    def __init__(self, client_name, amount):
        self.client_name = client_name
        self.amount = amount

    def generate_invoice(self):
        return f"Invoice for {self.client_name} | Amount: {self.amount}"

inv = Invoice("Riya", 5000)
print(inv.generate_invoice())  # Expected: Invoice for Riya | Amount: 5000
