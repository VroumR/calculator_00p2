from shape import Shape

class Rectangle(Shape):
    def __init__(self, _id , width , height):
        super().__init__(shape_id=_id , shape_type= "rectangle")
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height
    
    def get_perimeter(self):
        return 2* (self.width + self.height)
    
    def to_dict(self):
        return self.__dict__
    
    