class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age  #access__age is a more intuitive way to access the private attribute __age

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    def study(self):
        print(f"{self.name} is studying.")

class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    def teach(self):
        print(f"{self.name} is teaching.")

person1 = Person("Lina", 20)
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
print(f"Name: {person1.name}\n Age: {person1.get_age()}") 
print(f"Name: {student1.name}\n Age: {student1.get_age()}") 
student1.study()
print(f"Name: {teacher1.name}\n Age: {teacher1.get_age()}") 
teacher1.teach()

class Teacher(Person):
    def teach(self):
        return f"{self.name} is teaching"


teacher1 = Teacher("Mona", 30)
print(f"Name: {teacher1.name}")
print(f"Age: {teacher1.get_age()} (note this age is privately accessed)")
print(teacher1.teach())

class Student(Person):
    def study(self):
        return f"{self.name} is studying"

    def role(self):
        return f"{self.name} is a student"


class Teacher(Person):
    def teach(self):
        return f"{self.name} is teaching"

    def role(self):
        return f"{self.name} is a teacher"


student1 = Student("Lina", 20)
print(f"Name: {student1.name}")
print(f"Age: {student1.get_age()}")
print(student1.study())
print(student1.role())

teacher1 = Teacher("Mona", 30)
print(f"Name: {teacher1.name}")
print(f"Age: {teacher1.get_age()}")
print(teacher1.teach())
print(teacher1.role())

class Principal(Person):
    def manage_school(self):
        return f"{self.name} is managing the school"

    def role(self):
        return f"{self.name} is the principal"


student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)

print(f"Name: {student1.name}")
print(f"Name: {teacher1.name}")
print(f"Name: {principal1.name}")

print(f"Age: {student1.get_age()}")
print(student1.study())
print(student1.role())

print(f"Age: {teacher1.get_age()}")
print(teacher1.teach())
print(teacher1.role())

print(f"Age: {principal1.get_age()}")
print(principal1.manage_school())
print(principal1.role())

class GuidanceCounselor(Person):
    def assist_students(self):
        return f"{self.name} is assisting students"

    def role(self):
        return f"{self.name} is a guidance counselor"


counselor1 = GuidanceCounselor("Ms. Cruz", 38)
print(f"Name: {counselor1.name}")
print(f"Age: {counselor1.get_age()}")
print(counselor1.assist_students())
print(counselor1.role())

people = [
    Student("Lina", 20),
    Teacher("Mona", 30),
    Principal("Mr. X", 55),
    GuidanceCounselor("Ms. Cruz", 38),
]

for person in people:
    print(f"Name: {person.name} | Age: {person.get_age()} | Role: {person.role()}")

# --- Reflection Questions ---

# 1. How does encapsulation protect information in the Person class?
# Storing age in _age and accessing it through get_age() keeps data access controlled and reduces accidental modification outside the class.

# 2. How does Student inherit features from Person?
# Student(Person) subclasses Person, reusing __init__, name, _age, and get_age() without rewriting them.

# 3. Why can role() produce different results for different objects?
# Each subclass overrides role() with its own behavior, so calling person.role() runs the method defined on that object's class.

# 4. Why is Person made an abstract class?
# Making Person inherit from ABC with an abstract role() method prevents direct instantiation of Person and requires subclasses to implement role().

# 5. How do the four pillars work together in this program?
# Abstraction defines the role() contract in Person, inheritance shares common attributes and get_age(), encapsulation protects _age, and polymorphism lets different roles respond to the same role() call.

    

