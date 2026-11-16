"""Create a lambda function that takes two numbers and returns their sum and product as a tuple. 
Use it to process the pairs (3, 4), (5, 2), and (7, 8).<br><br><em><strong>Hint:</strong> 
You can return multiple values from a lambda by returning a tuple: (a+b, a*b).</em>"""


sum_product = lambda a, b: (a + b, a * b)
print(sum_product(3, 4))
print(sum_product(5, 2))
print(sum_product(7, 8))