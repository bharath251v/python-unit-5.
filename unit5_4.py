class Student:  
  def __init__(self):  
      self._name = "Pavan"   
     self.__marks = 5000 

   def display(self):   
     print("Name:", self._name) 
       print("Marks:", self.__marks)
 

 Programss = Student()
 s.display()