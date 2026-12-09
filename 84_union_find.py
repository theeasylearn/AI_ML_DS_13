total_elements = 5
# parent = list(range(total_elements))
parent = [0,1,2,3,4]
print(parent) 
# exit

def find(element):
    # Follow parents until the root is found
    while parent[element] != element:
        element = parent[element]
    return element

def union(first_element, second_element):
    first_root = find(first_element)
    second_root = find(second_element)
    if first_root != second_root:
        parent[second_root] = first_root

union(0, 1)
union(2, 3)
union(1, 2)

print("Parent list:", parent)
print("0 and 3 connected:", find(0) == find(3))
print("0 and 4 connected:", find(0) == find(4))