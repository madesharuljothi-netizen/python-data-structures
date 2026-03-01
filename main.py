list1 = ['Apple', 'Guava', 'Mango', 'Banana', 'Kiwi']

print(len(list1))
print(list1[0])
print(list1[-1])

list1.append('papaya')
print("updated list:", list1)

list1.remove('Guava')
print("updated list:", list1)

list1.sort()
print("reversed list;", list1)

list1.pop(1)
print("updated list:", list1)

list1.reverse()
print("reversed list :", list1)

print("multiplication on list;", list1)

list1 = list1[:4]
print("sliced list ;", list1)

list1.clear()
print("updated list:", list1)