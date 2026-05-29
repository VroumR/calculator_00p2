

class Shape:
    def __init__(self, shape_id, shape_type):
        self.id = shape_id
        self.shape_type = shape_type

    def get_area(self):
        pass 

    def get_perimeter(self):
        pass

    def to_dict(self):
        pass 

    def __str__(self):
         return f"ID: {self.id}, Type: {self.shape_type}"
    
    def __repr__(self):
        return f"{type(self)} , info : {self.__dict__}"