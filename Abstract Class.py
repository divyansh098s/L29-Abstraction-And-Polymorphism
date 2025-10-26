from abc import ABC , abstractmethod

class Absclass (ABC) :
    def print(self,x) :
        print("Passed Value : " , x)
    
    @abstractmethod
    def task(self) :
        print("We Are Inside Absclass Task")

class test_class(Absclass) :
    def task(self) :
        print("We Are Inside Test_Class Task")

test_obj = test_class()
test_obj.task()
test_obj.print(100)