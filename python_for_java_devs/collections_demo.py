"""
Collections in Python
=====================

Java -> Python Mapping:
- ArrayList -> list
- HashMap   -> dict
- HashSet   -> set
- LinkedList-> collections.deque
- Stack     -> list (append/pop)
- Queue     -> queue.Queue or collections.deque
"""

from collections import deque

def list_demo():
    print("--- ArrayList / List Demo ---")
    # Java: List<String> list = new ArrayList<>();
    my_list = ["Apple", "Banana", "Cherry"]
    
    # Add
    my_list.append("Date")
    # Get
    print(f"Element at 1: {my_list[1]}") # Banana
    # Size
    print(f"Size: {len(my_list)}")
    # Loop
    for item in my_list:
        print(item, end=" ")
    print()

def dict_demo():
    print("\n--- HashMap / Map Demo ---")
    # Java: Map<String, Integer> map = new HashMap<>();
    my_map = {"One": 1, "Two": 2}
    
    # Put
    my_map["Three"] = 3
    # Get
    print(f"Value for 'Two': {my_map.get('Two')}")
    # KeySet loop
    for key, value in my_map.items():
        print(f"{key}->{value}", end=" | ")
    print()

def set_demo():
    print("\n--- HashSet / Set Demo ---")
    # Java: Set<Integer> set = new HashSet<>();
    my_set = {1, 2, 3, 3, 2} # Duplicates removed automatically
    
    my_set.add(4)
    print(f"Set: {my_set}") # Order is not guaranteed in standard sets (implementation dependent)
    
    # Contains check
    if 2 in my_set:
        print("Set contains 2")

def stack_queue_demo():
    print("\n--- Stack & Queue Demo ---")
    
    # Stack using List
    # Java: Stack<Integer> s = new Stack<>();
    stack = []
    stack.append(10) # push
    stack.append(20)
    print(f"Popped from stack: {stack.pop()}") # 20 (LIFO)
    
    # Queue using Deque (Double Ended Queue) - efficient for queues
    # Java: Queue<String> q = new LinkedList<>();
    q = deque()
    q.append("First")
    q.append("Second")
    print(f"Dequeued: {q.popleft()}") # First (FIFO)

if __name__ == "__main__":
    list_demo()
    dict_demo()
    set_demo()
    stack_queue_demo()
