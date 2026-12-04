# Save this function in a separate file named mymodule.py
 def add(a, b):   
 return a + b 

# Save the following code in another file in the same folder:
 import mymodule


 a = 10
 b = 20
 print("Sum:", mymodule.add(a, b))