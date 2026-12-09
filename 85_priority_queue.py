priority_queue = []


def enqueue(document, priority):
    priority_queue.append((priority, document))


def dequeue():
    if len(priority_queue) == 0:
        return None

    best_index = 0

    # Find the smallest priority number
    for index in range(1, len(priority_queue)):
        if priority_queue[index][0] < priority_queue[best_index][0]:
            best_index = index

    return priority_queue.pop(best_index)


# Insert documents into the priority queue
enqueue("Report", 3)
enqueue("Invoice", 1)
enqueue("Letter", 4)
enqueue("Receipt", 2)

# Remove documents according to their priority
while len(priority_queue) > 0:
    priority, document = dequeue()
    print(document, priority)