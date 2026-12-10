priority_queue = [] #empty list

#used to insert item with priority in queue
def enqueue(document, priority):
    priority_queue.append((priority, document))

#used to delete item from priority queue as per priority 
def dequeue():
    if len(priority_queue) == 0:
        return None

    best_index = 0

    # Find the smallest priority number
    for index in range(1, len(priority_queue)):
        if priority_queue[index][0] < priority_queue[best_index][0]:
            best_index = index

    return priority_queue.pop(best_index)

while True:
    print("Press 1 to insert new item in priority queue")
    print("Press 2 to delete item in priority queue")
    print("Press 0 to stop")
    choice = int(input("Enter your choice"))
    if choice == 1:
        task = input("Enter task ")
        priority = int(input("Enter priority (between 1 to 5)"))
        enqueue(task,priority)
    elif choice == 2:
        priority, document = dequeue()
        print(document, priority)
    elif choice == 0:
        print("Thank you ")
        break 
    else:
        print("invalid choice ")