import json
from rectangle import Rectangle
from triangle import Triangle
from circle import Circle
from hexagon import Hexagon
from square import Square


class ShapeManager():
#     SHAPE_CLASSES = {
#     "square": (Square, ["id", "side"]),
#     "rectangle": (Rectangle, ["id", "width", "height"]),
#     "circle": (Circle, ["id", "radius"]),
#     "triangle": (Triangle, ["id", "base", "height", "side_a", "side_b", "side_c"]),
#     "hexagon": (Hexagon, ["id", "side"]),
# }

    def __init__(self):
        self.shapes = []
        self.load_from_json()

    def create_shape(self, shape):
        self.shapes.append(shape)
        self.save_to_json()

    def get_all_shapes(self):
        return self.shapes
    

    def save_to_json(self):
        shapes = self.get_all_shapes()
        
        list_of_new_dict = []
        for shape in shapes:
            new_dict = shape.to_dict()
            list_of_new_dict.append(new_dict)

        
        with open("shapes.json", "w", encoding="utf-8") as f :
            json.dump(list_of_new_dict, f , indent=4,ensure_ascii=False)


    def load_from_json(self):
        self.shapes = []
        
        try:
            with open("shapes.json", "r", encoding="utf-8") as f:
                data = json.load(f)

        except FileNotFoundError:
            data = []

        except json.JSONDecodeError:
            data = []

        for shape in data:
            if shape["shape_type"] == "square":
                new_square = Square(shape["id"], shape["side"])
                self.shapes.append(new_square)

            elif shape["shape_type"] == "rectangle":
                new_rectangle = Rectangle(shape["id"], shape["width"], shape["height"])
                self.shapes.append(new_rectangle)

            elif shape["shape_type"] == "circle":
                new_circle = Circle(shape["id"], shape["radius"])
                self.shapes.append(new_circle)

            elif shape["shape_type"] == "triangle":
                new_triangle = Triangle(
                    shape["id"],
                    shape["base"],
                    shape["height"],
                    shape["side_a"],
                    shape["side_b"],
                    shape["side_c"]
                )
                self.shapes.append(new_triangle)

            elif shape["shape_type"] == "hexagon":
                new_hexagon = Hexagon(shape["id"], shape["side"])
                self.shapes.append(new_hexagon)

    def update_shape(self, shape_id, new_data):
        for shape in self.shapes:
            if shape.id == shape_id:

                for key in new_data:
                    if not hasattr(shape, key):  #bodek im yesh a goood key 
                        return False

                    if key == "id" or key == "shape_type": # bodek chelo yahol lichanot a key chel achem
                        return False

                for key, value in new_data.items():
                    setattr(shape, key, value)

                self.save_to_json()
                return True

        return False

    def delete_shape(self, shape_id):
        for shape in self.shapes:
            if shape.id == shape_id:
                self.shapes.remove(shape)
                self.save_to_json()
                return True

        return False
    
    def get_next_id(self):
        if not self.shapes:
            return 1

        max_id = 0

        for shape in self.shapes:
            if shape.id > max_id:
                max_id = shape.id

        return max_id + 1


  
        

