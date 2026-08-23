from src.Sortari.generic_sort import GenericSort

class GnomeSort(GenericSort):
    def __init__(self, key=None, reverse=False, cmp=None):
        super().__init__(key, reverse, cmp)

    def sort(self, iterable):
        """
        Implementare Gnome Sort
        """
        items = list(iterable)
        n = len(items)
        index = 0

        while index < n:
            if (index == 0 or
            (self.key(items[index]) if self.key else items[index]) >= (self.key(items[index - 1]) if self.key else items[index - 1])):
                index += 1
            else:
                items[index], items[index - 1] = items[index - 1], items[index]
                index -= 1

        return self.apply_cmp_and_reverse(items)