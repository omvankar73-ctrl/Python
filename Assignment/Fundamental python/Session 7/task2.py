"""Create a loop that goes through the following list:
 ['Pizza', 'Burger', 'Pasta', 'Sandwich', 'Burger King'], and breaks the loop when
   it finds 'Burger King', printing 'Found Burger King, stopping search.
'"""

l=['Pizza', 'Burger', 'Pasta', 'Sandwich', 'Burger King']
for dish in l:
    if dish=='Burger King':
        print("Found Burger King")
        print("Stopping search")
        break
    print(dish)