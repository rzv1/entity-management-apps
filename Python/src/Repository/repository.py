class RepoError(Exception):
    pass

class Repo:
    def __init__(self):
        self.__items = []

    def search_item(self, id_):
        gasit = False
        for item in self.__items:
            if item.getId() == id_:
                gasit = True
        return gasit

    def add_item(self, item):
        if not self.search_item(item.getId()):
            self.__items.append(item)
        else:
            raise RepoError("Id deja existent!\n")

    def remove_item(self, id_item):
        if self.search_item(id_item):
            self.__items.remove(self.find_by_id(id_item))
        else:
            raise RepoError("Id inexistent!\n")

    def update_item(self, new_item):
        for ind, item in enumerate(self.__items):
            if item.getId() == new_item.getId():
                self.__items[ind] = new_item

    def find_by_id(self, id_):
        gasit = False
        for item in self.__items:
            if item.getId() == id_:
                return item
        if not gasit:
            raise RepoError("Id inexistent!\n")

    def get_all(self):
        return self.__items

    def size(self):
        return len(self.__items)