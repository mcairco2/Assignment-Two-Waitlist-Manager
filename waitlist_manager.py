# Create a Node class to represent each customer in the waitlist
class Node:
    def __init__(self, name):
        self.name = name
        self.next = None
 

# Create a LinkedList class to manage the waitlist
class LinkedList:
    def __init__(self):
        self.head = None
    
    def add_front(self, name):
        #add customer to the front of the waitlist
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node
        print(f"{name} added to the front of the waitlist")

    def add_end(self, name):
        #add customer to the end of the waitlist
        new_node = Node(name)
        if not self.head:
            self.head = new_node
            print(f"{name} added to the end of the waitlist")
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        print(f"{name} added to the end of the waitlist")

    def remove(self, name): #remove customer by name from the waitlist.
        current = self.head
        prev = None

        while current: 
            if current.name == name:
                if prev:
                    prev.next = current.next
                else: 
                    self.head = current.next
                print (f"Removed {name} from the waitlist")
                return
            prev = current
            current = current.next
        print(f"{name} not found")

    def print_list(self): #prints current waitlist
        if not self.head:
            print("The waitlist is empty")
            return
        print("Current waitlist:")
        current = self.head
        while current:
            print(f"- {current.name}")
            current = current.next
    

def waitlist_manager():
    waitlist = LinkedList()
    
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            waitlist.add_front(name)
            

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            waitlist.add_end(name)
            

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            waitlist.remove(name)
            
            
        elif choice == "4":
            print("Current waitlist:")
            waitlist.print_list()

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else: 
            print("Invalid option, please choose 1-5.")
            

# Call the waitlist_generator function to start the program
if __name__ == "__main__":
    waitlist_manager()

'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?
#   The waitlist is implemented as a single linked list. Each customer is represented by a Node object, which 
# scores their name and a references to the next Node. The LinkedList class manages these nodes and keeps track of 
# the first node through the head attribute. Adding to the front simply reassigns the head, while adding to the end 
# requires traversing the list. Removing searches for a matching name and updates pointers to skip over the removed
# node. Printing walks through the lsit from head to end.

- What role does the head play?
#  The head represents the start of the waitlist and is criticla to accessing all customers. Every operation begins
# at the head and traverses through the linked nodes. If the head is lost or incorrectly reassigned, the rest of the 
# list becomes inaccessible. Special care is taken when adding to the front or removing the first element since these 
# operations modify the head directly.

- When might a real engineer need a custom list like this?
#  Engineers may implement custom linked lists when standard data structures don't provide the control or efficiency
# needed. For example, a ticketing system might require specialized waitlists where priority users are frequently added 
# to the front, which is more efficient with linked lists than arrays. In performance-sensitive systems such as messaging
# queues or streaming pipelines, engineers may aviod overhead from built-in structures and instead implement lightweight, 
# purpose-build lists. Building data structures from scratch also stenghtens understanding of how high-level collections 
# operate internally, which is invaluable for debugging and optimization in real-world applications.
#
'''
