from shape import Shape
import math

class Hexagon(Shape):
    
    def __init__(self, _id , side):
        super().__init__(shape_id=_id, shape_type="hexagon")
        self.side = side

    def get_area(self):
        return (3 * math.sqrt(3) * self.side ** 2 ) / 2 
    
    def get_perimeter(self):
        return self.side * 6 
    
    def to_dict(self):
        return self.__dict__
    


