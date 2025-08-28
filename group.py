from pygame import sprite
from threading import Thread



class GroupManager():
    __groups = {
        "default":sprite.Group()
    }

    @staticmethod
    def new(group):
        if not group in GroupManager.__groups:
            GroupManager.__groups[group] = sprite.Group()

    @staticmethod
    def add(group,entity):
        if group in GroupManager.__groups:
            GroupManager.__groups[group].add(entity)
        else :
            GroupManager.new(group)
            GroupManager.__groups[group].add(entity)

    @staticmethod
    def update():
        for g in GroupManager.__groups:
            Thread(target=GroupManager.__groups[g]).start()
