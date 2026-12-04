class Parent:  
  def display(self):
        print("Parent class")

 class Child(Parent):  
  def display(self):    
    print("Child class")

 p = Parent()
 c = Child()
 p.display()
 c.display()