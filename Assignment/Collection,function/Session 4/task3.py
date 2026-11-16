"""Convert the tuple order = ('Burger', 'Fries', 'Coke') into a list, add 'Ice Cream' to the end, 
then convert it back to a tuple and print the final tuple."""

order = ('Burger', 'Fries', 'Coke')
l=list(order)
l.append('Ice Cream')
final_order=tuple(l)
print(final_order)