class AccountPINChecker:
    def __init__(self, account_holder, initial_pin):
        self.account_holder = account_holder
        # 1. Create private account data using double underscores
        self.__pin = initial_pin 

    # 3. Safe setter method with validation logic
    def set_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
            print(f"Success: PIN updated safely for {self.account_holder}!")
        else:
            print("Error: Invalid PIN! It must be exactly 4 digits.")

    # Getter method to safely read the pin if needed
    def get_pin(self):
        return self.__pin

    # 4. Use the __str__ special function to control how object prints
    def __str__(self):
        return f"Account Holder: {self.account_holder} | PIN Status: Secured (****)"


# --- Demonstration & Testing ---

# Create a new account object
my_account = AccountPINChecker("Alice", "1234")

# Test 1: Control display with __str__ using print()
print("--- 1. Testing __str__ Display ---")
print(my_account)  # Output: Account Holder: Alice | PIN Status: Secured (****)
print()

# Test 2: Test how private attributes behave outside the class
print("--- 2. Testing Private Attribute Behavior ---")
try:
    print(my_account.__pin)  # This will fail
except AttributeError as e:
    print(f"Expected Error Caught: {e}")
print()

# Test 3: Safe updating using setter method
print("--- 3. Testing Setter Method (Validation) ---")
my_account.set_pin("abc")       # Invalid: Will trigger error check
my_account.set_pin("56789")     # Invalid: Will trigger error check
my_account.set_pin("9876")      # Valid: Successfully updates private attribute

print(f"Verified Current PIN: {my_account.get_pin()}")
