"""
Exceptions and Garbage Collection in Python
===========================================

Exceptions:
- Java: try { ... } catch (Exception e) { ... } finally { ... }
- Python: try: ... except Exception as e: ... finally: ...
- Python also has an 'else' block for try: runs if NO exception occurs.

Garbage Collection (GC):
- Python uses Reference Counting + Cyclic GC.
- Java uses Tracing GC (Mark and Sweep, G1, etc.).
- You generally don't control GC in simple Python scripts, but you can force it.
- `__del__` is the destructor (like Java's deprecated `finalize()` but more immediate on ref count 0).
"""

import gc
import sys

class Resource:
    def __init__(self, name):
        self.name = name
        print(f"Resource '{self.name}' allocated.")

    def __del__(self):
        """
        Destructor. verify for yourself when this runs.
        Java: ~finalize() (deprecated/removed in newer Java versions)
        """
        print(f"Resource '{self.name}' is being garbage collected.")

    def risky_operation(self):
        if self.name == "Bad":
            raise ValueError("Something went wrong with the Bad resource!")
        print(f"Resource '{self.name}' operated successfully.")

def exception_demo():
    print("\n--- Exception Handling ---")
    
    # Java: try-with-resources (AutoCloseable)
    # Python: context managers (with statement)
    # We will just show basic try-except here for direct comparison to try-catch
    
    resources = [Resource("Good"), Resource("Bad")]
    
    for r in resources:
        try:
            print(f"Attempting risky op on {r.name}...")
            r.risky_operation()
        
        except ValueError as e:
            # Java: catch (ValueError e)
            print(f"CAUGHT ERROR: {e}")
        
        except Exception as e:
            # Java: catch (Exception e) - generic catch all
            print(f"CAUGHT UNEXPECTED: {e}")
        
        else:
            # Only runs if NO exception happened
            print("Success! (Else block)")
        
        finally:
            # Java: finally { ... }
            print("Cleanup check (Finally block) - always runs.")

def gc_demo():
    print("\n--- Garbage Collection ---")
    
    # Create object
    obj = Resource("Temporary")
    
    # Reference counting: count is 1
    print(f"Ref count: {sys.getrefcount(obj) - 1}") # -1 because getrefcount adds one
    
    # Delete reference
    print("Deleting reference...")
    del obj
    # 'Temporary' resource should trigger __del__ here immediately due to ref count 0
    
    print("Forcing GC collection manually...")
    gc.collect() # Like System.gc() in Java, hints to run GC (for cycles)

if __name__ == "__main__":
    exception_demo()
    gc_demo()
    print("\nEnd of script.")
