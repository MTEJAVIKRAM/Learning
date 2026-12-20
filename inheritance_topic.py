'''
single inheritance
multilevel inheritance
hierarichical inheritance
multiple inheritance

'''

# 1.Single Inheritance

class parent():
    def output(self):
        print(" I am the Parent")
class child(parent):
    def outputc(self):
        print(" I am the child")
c=child()
c.outputc() #Child Method
c.output()  #Parent Method




# 2.Multilevel Inheritance

class grandparent():
    def outputgp(self):
        print(" I am the Grand Parent")
class parent(grandparent):
    def output(self):
        print(" I am the Parent")
class child(parent):
    def outputc(self):
        print(" I am the child")
c=child()
c.outputc() #Child Method
c.output()  #Parent Method
c.outputgp() #GrandParent Method



# 3.Hierarichical Inheritance

class parent():
    def output(self):
        print(" I am the parents")
class child1(parent):
    def outputc1(self):
        print(" I am the child1")
class child2(parent):
    def outputc2(self):
        print(" I am the child2")
c=child1()
c2=child2()
 
c.outputc1()
c.output()
c2.outputc2() 
c2.output() 




# 4.Multiple Inheritance

class father():
    def outputf(self):
        print(" I am the father")
class mother():
    def outputm(self):
        print(" I am the mother")
class child(father, mother):
    def outputc(self):
        print(" I am the child")
c=child()
c.outputc()
c.outputf()  
c.outputm() 