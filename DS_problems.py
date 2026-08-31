##🔹 LIST
##1.Read a list of integers and print its sum.

##n = int(input("Enter number of elements: "))
##numbers = []
##for i in range(n):
##    num = int(input())
##    numbers.append(num)
##print("Sum =", sum(numbers))


##2.find the maximum and minimum element in a list.

##a=int(input("enter number of elements :"))
##numbers=[]
##for i in range(a):
##    num=int(input())
##    numbers.append(num)
##print("maximum number:",max(numbers))    
##print("minimum number:",min(numbers))    


##3.Count how many times a given number appears in a list.

##a=int(input("enter number of elements :"))
##numbers=[]
##for i in range(a):
##    num=int(input())
##    numbers.append(num)
##b=int(input("enter which element you want to count :"))
##print("count:",numbers.count(b))


##4.Reverse a list without using reverse().

##a=int(input("enter number of elements :"))
##numbers=[]
##for i in range(a):
##    num=int(input())
##    numbers.append(num)
##print("Reversed List:")
##for i in range(len(numbers)-1, -1, -1):
##    print(numbers[i], end=" ")


##5.Print all even numbers from a list.

##a=int(input("enter number of elements :"))
##numbers=[]
##for i in range(a):
##    num=int(input())
##    numbers.append(num)
##
##for num in numbers:
##    if(num%2==0):
##        print(num)



##6.Remove duplicate elements from a list.

##n = int(input("Enter number of elements: "))
##numbers = []
##for i in range(n):
##    numbers.append(int(input()))
##numbers = list(set(numbers))
##print("List after removing duplicates:")
##print(numbers)



##7.Find the second largest number in a list.

##n = int(input("Enter number of elements: "))
##numbers = []
##for i in range(n):
##    num = int(input())
##    numbers.append(num)
##numbers.sort()
##print("Second Largest =", numbers[-2])



##8.Merge two lists and sort the result.

##a = int(input("Enter size of first list: "))
##list1 = []
##for i in range(a):
##    num = int(input())
##    list1.append(num)
##b= int(input("Enter size of second list: "))
##list2 = []
##for i in range(b):
##    num = int(input())
##    list2.append(num)
##result = list1 + list2
##result.sort()
##print("Merged and Sorted List:")
##print(result)


## 9.Function to rotate a list left by K positions

##def rotate_left(arr, k):
##    n = len(arr)
##    if n == 0:
##        return arr
##    k = k % n
##    return arr[k:] + arr[:k]
##
### Example
##arr = [1, 2, 3, 4, 5]
##k = 2
##print(rotate_left(arr, k))



##10.	Find common elements between two lists.

##n1 = int(input("Enter size of first list: "))
##list1 = []
##for i in range(n1):
##    num = int(input())
##    list1.append(num)
##n2 = int(input("Enter size of second list: "))
##list2 = []
##for i in range(n2):
##    num = int(input())
##    list2.append(num)
##print("Common Elements:")
##for num in list1:
##    if num in list2:
##        print(num, end=" ")
##

##11.	Split a list into odd-index and even-index elements.

##a=int(input("enter number of elements"))
##numbers=[]
##for i in range(a):
##    num=int(input())
##    numbers.append(num)          
##even = []
##odd = []
##for i in range(len(numbers)):
##    if i % 2 == 0:
##        even.append(numbers[i])
##    else:
##        odd.append(numbers[i])
##print("Even Index Elements:", even)
##print("Odd Index Elements:", odd)


##13.	Check if a list is a palindrome.

##n = int(input("Enter number of elements: "))
##numbers = []
##for i in range(n):
##    numbers.append(int(input()))
##if numbers == numbers[::-1]:
##    print("Palindrome")
##else:
##    print("Not Palindrome")


##14.	Replace every element with the product of remaining elements.

##numbers = [1,2,3,4]
##result = []
##for i in range(len(numbers)):
##    product = 1
##    for j in range(len(numbers)):
##        if i != j:
##            product *= numbers[j]
##    result.append(product)
##print("Result:", result)


##15.Perform list operations based on user commands (append, pop, insert, etc.)
     
##n = int(input("Enter number of elements: "))
##numbers=[]
##for i in range(n):
##    numbers.append(int(input()))
##
##print("1. Append")
##print("2. Pop")
##print("3. Insert")
##print("4. Display")
##
##choice = int(input("Enter your choice: "))
##
##if choice == 1:
##    x = int(input("Enter element: "))
##    numbers.append(x)
##    print(numbers)
##
##elif choice == 2:
##    numbers.pop()
##    print(numbers)
##
##elif choice == 3:
##    pos = int(input("Enter position: "))
##    x = int(input("Enter element: "))
##    numbers.insert(pos, x)
##    print(numbers)
##
##elif choice == 4:
##    print(numbers)
##
##else:
##    print("Invalid Choice")



##🔹 SET 

##1.	Read N integers and print the number of unique elements.

##set={1,"python",1,3,4}
##print(set)


##2.	Find the union of two sets.

##a={1,2,3}
##b={2,5,4}
##print(a.union(b))


##3.	Find the intersection of two sets.

##
##a={1,2,3}
##b={2,5,4}
##print(a.intersection(b))


##4.	Print elements present in set A but not in set B.

##a={1,2,3}
##b={1,4,5,6}
##print(a.difference(b))



##5.	Check whether an element exists in a set.

##a={1,2,3,4,5}
##b=int(input("enter element to find :"))
##if b in a:
##    print("exist")
##else:
##    print("not exist")

##6.	Check if one set is a subset of another.

##a={4,5}
##b={4,5,6,7,8}
##print(a.issubset(b))

##7.	Find the symmetric difference of two sets.
##a={1,3,2,4}
##b={1,4}
##print(a.symmetric_difference(b))


##8.	Remove elements from a set using discard() and remove().

##a={1,2,3,4,5,6}
##a.discard(12)
##print(a)
##a.remove(2)
##print(a)


##9.	Calculate the average of distinct elements.
##
##a={1,2,3,4,5}
##b=sum(a)/len(a)
##print(b)

##10.	Perform set operations based on multiple queries.


##s = {10, 20, 30}
##
##print("Original Set:", s)
##
##s.add(40)
##print("After Add:", s)
##
##s.remove(20)
##print("After Remove:", s)
##
##s.discard(50)
##print("After Discard:", s)


##11.	Given multiple sets, find common elements in all sets.

##a={1,2,3,4,5,6}
##b={1,4,6,7,8,9}
##c={3,56,4,3,2}
##d=a.intersection(b,c)
##print(d)


##12.	Update a set using update, intersection_update, etc.
##set1 = {1, 2, 3}
##set2 = {3, 4, 5}
##
##set1.update(set2)
##print("After update:", set1)
##
##set3 = {1, 2, 3}
##set4 = {2, 3, 4}
##
##set3.intersection_update(set4)
##print("After intersection_update:", set3)
##

##13.	Find the maximum element after set operations.
##
##s = {10, 40, 20, 30}
##
##s.add(50)
##s.remove(20)
##s.discard(70)
##s.add(100)
##print("Maximum =", max(s))


##14.	Count how many elements are exclusive to each set.
##set1 = {1, 2, 3, 4}
##set2 = {3, 5, 6}
##
##only_set1 = set1 - set2
##only_set2 = set2 - set1
##
##print("Only in set1 =", len(only_set1))
##print("Only in set2 =", len(only_set2))
##


##🔹 TUPLE –


##1.	Create a tuple and print its length.

##
##a=(1,2,3,4)
##print(type(a))
##print(len(a))



##2.	Access elements using positive and negative indexing.
##
##t = (10, 20, 30, 40, 50)
##print("First Element =", t[0])
##print("second Element =", t[1])
##print("Third Element =", t[2])
##print("Last Element =", t[-1])
##print("Second Last =", t[-2])



##3.	Check if an element exists in a tuple.


##a=(1,2,3,4,5)
##b=int(input("enter element to find :"))
##if b in a:
##    print("exist")
##else:
##    print("not exist")


##4.	Convert a list into a tuple.

##list=[1,2,3,4,5]
##tuple=tuple(list)
##print(tuple)
##print(type(tuple))


##5.	Print all elements of a tuple.
##a=(1,2,3,4,5)
##print(a)


##6.	Find the maximum and minimum element in a tuple.

##a=(1,2,3,4,5)
##print(max(a))
##print(min(a))


##7.	Count frequency of an element in a tuple.
##
##a=(1,2,3,4,5,3,3)
##print(a.count(2))

##
##8.	Create a tuple of squares of numbers from 1 to N.

##
##n = int(input("Enter N: "))
##t = ()
##for i in range(1, n + 1):
##    t = t + (i * i,)
##print(t)


##9.	Unpack a tuple into variables.

##t = (10, 20, 30)
##a, b, c = t
##print(a)
##print(b)
##print(c)


##10.	Reverse a tuple.

##t = (10, 20, 30, 40, 50)
##
##print(t[::-1])


##11.	Create a tuple and compute its hash value.
##t = (10, 20, 30)
##print("Tuple =", t)
##print("Hash Value =", hash(t))


##12.	Find duplicate elements in a tuple.
##t = (10, 20, 30, 20, 40, 10)
##for i in t:
##    if t.count(i) > 1:
##        print(i)


##13.	Sort a tuple of tuples based on the second element.
##t = ((1, 13), (2, 21), (4, 2))
##result = sorted(t, key=lambda x: x[1])
##print(result)


##14.	Convert nested tuple to a flat tuple.

##t = ((1, 2), (3, 4), (5, 6))
##result = ()
##for i in t:
##    result = result + i
##print(result)


##15.	Check if all elements in a tuple are distinct.
##t=(1,2,2,4,5)
##if len(t) == len(set(t)):
##    print("All elements are distinct")
##else:
##    print("Duplicate elements found")


##Mixed of above three
##1.	Convert a list to a set to remove duplicates, then back to a tuple.

##list=[1,2,3,3,4]
##
##set=set(list)
##print(" set :",set)
##t=tuple(set)
##print("tuple :",t)



##2.	Find elements common in list and tuple using sets.

##list1 = [10, 20, 30, 40]
##t = (20, 30, 50, 60)
##s1 = set(list1)
##s2 = set(t)
##print(s1.intersection(s2))


##3.	Given a list of tuples, remove duplicate tuples.

######list1= [(1, 2), (3, 4), (1, 2), (5, 6)]
##s = set(list1)
##print(list(s))

##4.	Count unique words using list → set.

##words = ["apple", "banana", "apple", "orange", "banana","ap"]
##s = set(words)
##print("Unique words =", len(s))


##5.	Sort list of tuples by length and value.

##
##list1 = [(3, 4), (1,), (2, 5, 6), (2,)]
##list1.sort(key=lambda x: (len(x), x))
##print(list1)




##Inventory management
##
##inventory = {}
##
##while True:
##    print("\n1.Add Product\n2.Update Quantity\n3.Delete Product\n4.Check Stock\n5.Exit")
##    choice = int(input("Enter choice: "))
##
##    if choice == 1:
##        name = input("Product name: ")
##        qty = int(input("Quantity: "))
##        inventory[name] = qty
##
##    elif choice == 2:
##        name = input("Product name: ")
##        if name in inventory:
##            inventory[name] = int(input("New quantity: "))
##        else:
##            print("Product not found")
##
##    elif choice == 3:
##        name = input("Product name: ")
##        if name in inventory:
##            del inventory[name]
##            print("Product deleted")
##        else:
##            print("Product not found")
##
##    elif choice == 4:
##        name = input("Product name: ")
##        if name in inventory:
##            print("Stock:", inventory[name])
##        else:
##            print("Product not found")
##
##    elif choice == 5:
##        break



##Employee database

##employees = {}
##
##while True:
##    print("\n1.Add Employee\n2.Search Employee\n3.Update Employee\n4.Remove Employee\n5.Exit")
##    choice = int(input("Enter choice: "))
##
##    if choice == 1:
##        emp_id = input("Employee ID: ")
##        name = input("Name: ")
##        age = input("Age: ")
##        dept = input("Department: ")
##        employees[emp_id] = {"Name": name, "Age": age, "Department": dept}
##
##    elif choice == 2:
##        emp_id = input("Employee ID: ")
##        if emp_id in employees:
##            print(employees[emp_id])
##        else:
##            print("Employee not found")
##
##    elif choice == 3:
##        emp_id = input("Employee ID: ")
##        if emp_id in employees:
##            name = input("New Name: ")
##            age = input("New Age: ")
##            dept = input("New Department: ")
##            employees[emp_id] = {"Name": name, "Age": age, "Department": dept}
##        else:
##            print("Employee not found")
##
##    elif choice == 4:
##        emp_id = input("Employee ID: ")
##        if emp_id in employees:
##            del employees[emp_id]
##            print("Employee removed")
##        else:
##            print("Employee not found")
##
##    elif choice == 5:
##        break



##Student management system
##
##students = {}
##
##n = int(input("Enter number of students: "))
##
##for _ in range(n):
##    name = input("Student name: ")
##    subjects = int(input("Number of subjects: "))
##    marks = {}
##    for _ in range(subjects):
##        subject = input("Subject: ")
##        mark = int(input("Mark: "))
##        marks[subject] = mark
##    students[name] = marks
##
##highest = ""
##highest_total = 0
##
##for name, marks in students.items():
##    total = sum(marks.values())
##    average = total / len(marks)
##    print(name)
##    print("Total:", total)
##    print("Average:", average)
##    if total > highest_total:
##        highest_total = total
##        highest = name
##
##print("Highest Scorer:", highest)
##print("Marks:", highest_total)



### Online Shopping Management System
##
##products = []      # List
##details = []       # List of Tuples
##stock = {}         # Dictionary
##customers = set()  # Set
##
##while True:
##
##    print("\n1. Add Product")
##    print("2. Search Product")
##    print("3. Update Stock")
##    print("4. Delete Product")
##    print("5. Register Customer")
##    print("6. Place Order")
##    print("7. Calculate Total Bill")
##    print("8. Display Inventory")
##    print("9. Exit")
##
##    choice = int(input("Enter Choice: "))
##
##    # Add Product
##    if choice == 1:
##        pid = int(input("Enter Product ID: "))
##        name = input("Enter Product Name: ")
##        price = int(input("Enter Price: "))
##        qty = int(input("Enter Stock: "))
##
##        products.append(name)
##        details.append((pid, name, price))
##        stock[pid] = qty
##
##        print("Product Added")
##
##    # Search Product
##    elif choice == 2:
##        name = input("Enter Product Name: ")
##
##        for p in details:
##            if p[1] == name:
##                print("ID:", p[0])
##                print("Name:", p[1])
##                print("Price:", p[2])
##                print("Stock:", stock[p[0]])
##                break
##        else:
##            print("Product Not Found")
##
##    # Update Stock
##    elif choice == 3:
##        pid = int(input("Enter Product ID: "))
##
##        if pid in stock:
##            stock[pid] = int(input("Enter New Stock: "))
##            print("Stock Updated")
##        else:
##            print("Product Not Found")
##
##    # Delete Product
##    elif choice == 4:
##        pid = int(input("Enter Product ID: "))
##
##        for p in details:
##            if p[0] == pid:
##                details.remove(p)
##                products.remove(p[1])
##                del stock[pid]
##                print("Product Deleted")
##                break
##        else:
##            print("Product Not Found")
##
##    # Register Customer
##    elif choice == 5:
##        name = input("Enter Customer Name: ")
##        customers.add(name)
##        print("Customer Registered")
##
##    # Place Order
##    elif choice == 6:
##        pid = int(input("Enter Product ID: "))
##        qty = int(input("Enter Quantity: "))
##
##        if pid in stock:
##            if stock[pid] >= qty:
##                stock[pid] = stock[pid] - qty
##                print("Order Placed Successfully")
##            else:
##                print("Stock Not Available")
##        else:
##            print("Product Not Found")
##
##    # Calculate Total Bill
##    elif choice == 7:
##        pid = int(input("Enter Product ID: "))
##        qty = int(input("Enter Quantity: "))
##
##        for p in details:
##            if p[0] == pid:
##                bill = p[2] * qty
##                print("Total Bill =", bill)
##                break
##        else:
##            print("Product Not Found")
##
##    # Display Inventory
##    elif choice == 8:
##        print("\nInventory:")
##        for p in details:
##            print("ID:", p[0], "Name:", p[1], "Price:", p[2], "Stock:", stock[p[0]])
##
##    # Exit
##    elif choice == 9:
##        print("Thank You!")
##        break
##
##    else:
##        print("Invalid Choice")

 

###Hospital Management system
##patients = []
##details = []
##records = {}
##admitted = set()
##
##while True:
##    print("\n1.Add Patient")
##    print("2.Search Patient")
##    print("3.Update Record")
##    print("4.Discharge Patient")
##    print("5.Admit Patient")
##    print("6.Display Details")
##    print("7.Count Admitted")
##    print("8.Check Admitted")
##    print("9.Exit")
##
##    ch = int(input("Enter Choice: "))
##
##    if ch == 1:
##        pid = input("Patient ID: ")
##        name = input("Name: ")
##        age = input("Age: ")
##
##        patients.append(name)
##        details.append((pid, name, age))
##        records[name] = input("Medical Record: ")
##
##    elif ch == 2:
##        name = input("Patient Name: ")
##        if name in patients:
##            print("Patient Found")
##            for i in details:
##                if i[1] == name:
##                    print(i)
##            print("Record:", records[name])
##        else:
##            print("Patient Not Found")
##
##    elif ch == 3:
##        name = input("Patient Name: ")
##        if name in records:
##            records[name] = input("New Record: ")
##            print("Record Updated")
##        else:
##            print("Patient Not Found")
##
##    elif ch == 4:
##        name = input("Patient Name: ")
##        admitted.discard(name)
##        print("Patient Discharged")
##
##    elif ch == 5:
##        name = input("Patient Name: ")
##        admitted.add(name)
##        print("Patient Admitted")
##
##    elif ch == 6:
##        print("Patient Details")
##        for i in details:
##            print(i, "Record:", records[i[1]])
##
##    elif ch == 7:
##        print("Total Admitted Patients =", len(admitted))
##
##    elif ch == 8:
##        name = input("Patient Name: ")
##        if name in admitted:
##            print("Patient is Admitted")
##        else:
##            print("Patient is Not Admitted")
##
##    elif ch == 9:
##        break































