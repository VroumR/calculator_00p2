from shape import Shape
import math

class Circle(Shape):
    def __init__(self , _id , radius):
        super().__init__(shape_id=_id , shape_type="circle")
        self.radius = radius 

    def get_area(self):
        return math.pi * self.radius ** 2 
    
    def get_perimeter(self):
        return 2 * math.pi * self.radius 
    

    def to_dict(self):
        return self.__dict__