from pygame import *
from group import GroupManager
from ctypes import c_float

class Entity(sprite.Sprite):
    def __init__(self , group = "default" , x = 0 , y = 0 , scale = (50,50)):
        super(Entity , self).__init__()
        GroupManager.add(group,self)
        self.x = c_float(x)
        self.y = c_float(y)
        self.scale_y = c_float(scale[1])
        self.scale_x = c_float(scale[0])
    
    def update(self):
        pass

