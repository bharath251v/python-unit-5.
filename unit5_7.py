 Multiple inheritance
 class Father:  
  def father(self):
        print("Father class")

 class Mother:
def mother(self): 
       print("Mother class")

 class Child(Father, Mother):
pass

 c = Child() 
c.father()
 c.mother()

 # Multilevel inheritance 
class Student:  
  def show(self): 
       print("Student class")

 class Marks(Student):  
  def marks(self):  
      print("Marks: 90") 

class Result(Marks): 
   def result(self):   
     print("Result: Pass")

 r = Result()
 r.show()
 r.marks()
 r.result() 