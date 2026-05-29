from shape import Shape 

class Triangle(Shape):
    def __init__(self, _id , base , height, side_a ,side_b , side_c):
        super().__init__(shape_id=_id, shape_type="triangle")
        self.base = base 
        self.height = height 
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c


    def get_area(self):
        return (self.base * self.height) / 2 
    
    def get_perimeter(self):
        return self.side_a + self.side_b + self.side_c
    
    def to_dict(self):
        return self.__dict__