# Write a program to overload the less than and equal to operator for example create objects obj1 and obj2 with values 3 and 4 to compare values respectedly you can additionaly get more object to try different values
class A:
    def __init__(self,a):
        self.a = a
    def __lt__(self,other):
        if (self.a < other.a):
            return "ob1 is less than ob2"
        else:
            return "ob2 is less than ob1"
    def __eq__(self,other):
        if (self.a == other.a):
            return "both are equal"
        else:
            return "they are unequal"
ob1 = A(2)
ob2 = A(3)
print("passed values: ", ob1.a, ob2.a)
print(ob1 < ob2)

ob3 = A(4)
ob4 = A(4)
print("passed values: ", ob3.a, ob4.a)
print(ob3 == ob4)
