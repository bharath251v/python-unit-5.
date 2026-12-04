# Folder structure:
 # mypackage/
 #     __init__.py
 #     addition.py 
#     multiplication.py
 #
 # addition.py: 
def add(a, b): 
   return a + b

 # multiplication.py:
 def multiply(a, b): 
   return a * b

 # Main program (save outside the package folder): 
from mypackage.addition import add 
from mypackage.multiplication import multiply

 print("Sum:", add(10, 20))
 print("Product:", multiply(10, 20))