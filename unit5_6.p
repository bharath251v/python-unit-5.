class Person:  
  def display_name(self): 
       print("Name: Pavan")

 class Student(Person): 
   def display_marks(self):      
  print("Marks: 85")

 s = Student()
 s.display_name() 
s.display_marks()