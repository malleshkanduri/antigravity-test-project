"""
OOP and Static Concepts in Python for Java Developers
=====================================================

Key Differences:
1.  No 'new' keyword: instantiating a class is just `ClassName()`.
2.  `self` vs `this`: strict explicit requirement to pass `self` as the first argument in instance methods.
3.  Access Modifiers:
    - Public: No prefix (e.g., `self.name`). Accessible everywhere.
    - Protected: Single underscore (e.g., `self._name`). Convention only; technically accessible, but warns other devs "internal use only".
    - Private: Double underscore (e.g., `self.__name`). Name mangling occurs; harder to access from outside, but not impossible.
4.  Static:
    - `@staticmethod`: No implicit first argument. Like a Java static method in a utility class.
    - `@classmethod`: Implicit first argument is the class (`cls`). Useful for factory methods.
    - Class Variables: Defined directly in the class body. Shared by all instances (like Java `static` fields).
5.  Inheritance: Python supports multiple inheritance. `super()` is used to call parent methods.
"""

class Animal:
    # Static variable (Class variable)
    # Java: static int animalCount = 0;
    animal_count = 0

    def __init__(self, name):
        """Constructor. Java: public Animal(String name) { ... }"""
        self.name = name          # Public variable
        self._species = "Unknown" # Protected variable (convention)
        self.__secret_id = 123    # Private variable (name mangled)
        
        # Increment static variable
        Animal.animal_count += 1

    def make_sound(self):
        """Public method. Java: public void makeSound()"""
        print(f"{self.name} makes a generic sound.")

    def _internal_logic(self):
        """Protected method (convention). Java: protected void internalLogic()"""
        print("This is internal logic, subclasses can use it.")

    def __private_method(self):
        """Private method. Java: private void privateMethod()"""
        print("This is private, only accessible inside Animal.")

    def access_private(self):
        """Public accessor for private method"""
        print("Accessing private method from within class:")
        self.__private_method()

    @staticmethod
    def generic_info():
        """
        Static method. Does not access instance (self) or class (cls).
        Java: public static void genericInfo()
        """
        print("Animals are living beings. (Static Method)")

    @classmethod
    def get_animal_count(cls):
        """
        Class method. Can access class variables.
        Often used as alternative constructors (factories).
        """
        return f"Total animals created: {cls.animal_count}"


# Inheritance
# Java: class Dog extends Animal { ... }
class Dog(Animal):
    def __init__(self, name, breed):
        # Call parent constructor
        # Java: super(name);
        super().__init__(name)
        self.breed = breed
        # We can access protected members of parent
        self._species = "Canine"

    # Overriding method
    # Java: @Override public void makeSound()
    def make_sound(self):
        print(f"{self.name} (a {self.breed}) barks: Woof!")
        # accessing protected method of parent
        self._internal_logic()

    def try_access_private(self):
        print("Trying to access parent's private variable...")
        try:
            # This will fail
            print(self.__secret_id)
        except AttributeError as e:
            print(f"Failed! {e}")
            print("Explanation: __secret_id is name-mangled to _Animal__secret_id")

if __name__ == "__main__":
    print("--- Static Context ---")
    Animal.generic_info()
    print(Animal.get_animal_count())

    print("\n--- Object Creation ---")
    dog = Dog("Buddy", "Golden Retriever")
    cat = Animal("Whiskers")

    print(Animal.get_animal_count()) # Should be 2

    print("\n--- Polymorphism & Overriding ---")
    dog.make_sound()
    cat.make_sound()

    print("\n--- Access Modifiers ---")
    print(f"Public name: {dog.name}")         # OK
    print(f"Protected species: {dog._species}") # OK (but IDE might warn)
    
    dog.try_access_private()
    
    # "Private" variable access via name mangling (Java reflection equivalentish hack)
    # print(dog._Animal__secret_id) # This would work, but is bad practice.
