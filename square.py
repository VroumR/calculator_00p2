from shape import Shape

class Square(Shape):
    def __init__(self, _id , side):
        super().__init__(shape_id=_id, shape_type="square")
        self.side = side 


    def get_area(self):
            return self.side * self.side
        
    def get_perimeter(self):
            return self.side * 4 
        
    def  to_dict(self):
            return self.__dict__
        


