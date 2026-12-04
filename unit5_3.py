class Student:  
  college = "ABC College" 

   def instance_method(self):  
      print("Student name:", self.name) 

   @classmethod  
  def class_method(cls):   
     print("College:", cls.college) 

   @staticmethod   
 def static_method():    
    print("Welcome to Python")

 s = Student()
 s.name = "Pavan"
 s.instance_method()
 Student.class_method()
 Student.static_method()