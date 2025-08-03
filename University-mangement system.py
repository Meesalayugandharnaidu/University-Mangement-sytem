from abc import ABC, abstractmethod

class college(ABC):
      def __init__(self,name,age,id):
          self.__name=name
          self.__age=age
          self.__id=id
      #abstract method
      @abstractmethod
      def role(self):
          pass

     #concreate method
      def basic(self):
          return f"Name:{self.__name}\nAge:{self.__age}\nid:{self.__id}"
      def get_detail(self):
          return f"{self.basic() }\nRole:{self.role()}"


class student(college):

       def __init__(self,name,age,id,course):
           super().__init__(name,age,id)
           self.__id=id
           self.__course=course

       def role(self):
           return 'Student'

       def student_info(self):
           return f"{self.get_detail()} id:{self.__id} Course:{self.__course} "


class Admin(college):

    def __init__(self, name, age, id, email):
        super().__init__(name, age,id)
        self.__id = id
        self.__email = email

    def role(self):
        return 'Admin'

    def student_info(self):
        return f"{self.get_detail()} id:{self.__id} Course:{self.__email} "

class Prof(college):
    def __init__(self,name,age,id,dept):
        super().__init__(name,age,id)
        self.__id=id
        self.__dept=dept

    def role(self):
        return 'Proff'
    def prof_info(self):
        return f'{self.get_detail()} id:{self.__id} dept:{self.__dept}'



class universtiy:

    collegename='Codegnan'

    def __init__(self):
     self.__people=[]

    def display_addperson(self,person):
        self.__people.append(person)

    def display_people(self):

        if not self.__people:
           print('Not at registered')
        else:
            for person in self.__people:

             print(person.get_detail())

    @classmethod
    def collegenames(cls):
        return f"Welcome to University {cls.collegename}"

    # @staticmethod
    # def get_clg():
    #     return f'Welcome to Codegnan Institue!'

u=universtiy()
print(u.collegenames())

#
while True:
    print('Press 1 is Student:')
    print("Press 2 is Profos:")
    print("Press 3 is Admin::")
    print("Press 4  is display people:")
    print('Press 5 is Exit:')
    choice=int(input("Enter choice: "))

    if choice==1:
        name=input("Enter name:")
        age=int(input("Enter age:"))
        id=int(input("Enter id:"))
        course=input("Enter course:")
        s=student(name,age,id,course)
        u.display_addperson(s)
    elif choice==2:
        name = input("Enter name:")
        age = int(input("Enter age:"))
        id = int(input("Enter id:"))
        dept = input("Enter Dept:")
        p = Prof(name, age, id, dept)
        u.display_addperson(p)
    elif choice == 3:
        name = input("Enter name:")
        age = int(input("Enter age:"))
        id = int(input("Enter id:"))
        email = input("Enter email:")
        a = Admin(name, age, id, email)
        u.display_addperson(a)
    elif choice==4:
        print('Registered Peoples is:',u.display_people())


    elif choice==5:

        print("Thank you visit Again!")
        break
else:
    print('Invalid Option Sorry')




