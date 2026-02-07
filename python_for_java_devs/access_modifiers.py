"""
Access Modifiers Demo for Java Developers
------------------------------------------
Java:
    public: accessible everywhere.
    protected: accessible in package + subclasses.
    private: accessible only in class.

Python:
    public: (default, no prefix) accessible everywhere.
    protected: (_ prefix) accessible everywhere technically, but convention says "don't touch outside subclass".
    private: (__ prefix) name mangled, hard to access outside.
"""

class BankAccount:
    def __init__(self, owner, balance, pin):
        self.owner = owner       # Public
        self._balance = balance  # Protected (Convention: internal use/subclasses)
        self.__pin = pin         # Private (Name mangled to _BankAccount__pin)

    def deposit(self, amount):
        # Public method can access all
        if amount > 0:
            self._balance += amount
            print(f"Deposited {amount}. New balance: {self._balance}")

    def _update_ledger(self):
        # Protected method
        print("Internal usage: Updating ledger...")

    def __validate_pin(self, input_pin):
        # Private method
        return self.__pin == input_pin

    def withdraw(self, amount, pin):
        # Public method accessing private method and variable
        if self.__validate_pin(pin):
            if amount <= self._balance:
                self._balance -= amount
                self._update_ledger()
                print(f"Withdrew {amount}. Balance: {self._balance}")
            else:
                print("Insufficient funds.")
        else:
            print("Invalid PIN.")

if __name__ == "__main__":
    account = BankAccount("Java Dev", 1000, 1234)

    # 1. Public Access
    print(f"Owner: {account.owner}") # OK

    # 2. Protected Access (Single Underscore)
    # Java: Error if not same package/subclass
    # Python: Works, but IDE warns "Access to a protected member..."
    print(f"Balance (Protected): {account._balance}") 
    account._update_ledger()

    # 3. Private Access (Double Underscore)
    # Java: Compile-time error
    # Python: AttributeError: 'BankAccount' object has no attribute '__pin'
    try:
        print(account.__pin) 
    except AttributeError as e:
        print(f"\nDirect access to __pin failed: {e}")

    try:
        account.__validate_pin(1234)
    except AttributeError as e:
        print(f"Direct access to __validate_pin failed: {e}")

    # Name Mangling (The "secret" way to access private members - mainly for debugging)
    print(f"\nAccessing private via compiled name: {account._BankAccount__pin}")
