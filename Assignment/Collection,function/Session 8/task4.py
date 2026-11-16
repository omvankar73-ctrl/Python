"""Write a function called apply_coupon(amount, coupon_code=None) 
that applies a 10% discount if coupon_code is 'SAVE10'. 
Test the function with and without passing the coupon_code argument.<br><br><em><strong>
Constraint:</strong> Use a default value for coupon_code so the function works even if no coupon 
is provided.</em>"""

def apply_coupon(amount,coupon_code=None):
    if coupon_code == 'SAVE10':
        discount = amount * 0.10
        final_amount = amount - discount
        print("Original Amount:", amount)
        print("Discount:", discount)
        print("Final Amount:", final_amount)
    else:
        print("Original Amount:", amount)
        print("No coupon applied.")
        print("Final Amount:", amount)


# Test 1: With coupon code
apply_coupon(1000, 'SAVE10')

print()

# Test 2: Without coupon code
apply_coupon(1000)