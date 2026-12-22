def linkedList(value, nextAddress):
    return [value, nextAddress]  # Or (value, nextAddress) if immutable

# 2. Add to the front (cons / push)
def add_front(value, current_list): # O(1)
    return linkedList(value, current_list)

# 3. Get the first value (car / head)
def car(current_list): # O(1)
    if current_list is None:
        return None
    return current_list[0]

# 4. Get the rest of the list (cdr / tail)
def cdr(current_list): # O(1)
    if current_list is None:
        return None
    return current_list[1]

# 5. Prints all the elements on the likedlist from start (car/head) to end
def printLinkedList(current_list): # O(n)

    check = current_list[1]
    counter = 1
    while check != None:

        if counter == 1:
            print(current_list[0])

        counter += 1

        print(check[0])
        check = check[1]

    return counter # returns the size of the linkedlist 


mylist = None
mylist = linkedList(10, mylist)
mylist = add_front(20, mylist)
mylist = add_front(30, mylist)
mylist = add_front(40, mylist)
mylist = add_front(50, mylist)


print("-------------")
print("Front element:")
print(car(mylist))
print("-------------")
print("Rest of LinkedList other than front:")
print(cdr(mylist))
print("-------------")
print("All elements printed:")
size = printLinkedList(mylist)
print("-------------")
print("Size of the LinkedList:")
print(size)
print("-------------")


