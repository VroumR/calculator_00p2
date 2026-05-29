from shape_manager import ShapeManager
from square import Square
from rectangle import Rectangle

manager = ShapeManager()

s1 = Square(1,5)
r1 = Rectangle(2,4,5)


manager.create_shape(s1)
manager.create_shape(r1)

print(manager.get_all_shapes())