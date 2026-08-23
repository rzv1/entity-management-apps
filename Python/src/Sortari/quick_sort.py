from src.Sortari.generic_sort import GenericSort
class QuickSort(GenericSort):
    def __init__(self, key=None, reverse=False, cmp=None):
        super().__init__(key, reverse, cmp)

    def sort(self, items):
        """
        Implementare Quick Sort
        """
        items = list(items)
        items = self.__quick_sort(items, self.key)

        return self.apply_cmp_and_reverse(items)

    def __quick_sort(self, items, key):
        if len(items) <= 1:
            return items

        pivot = items[0]
        if key:
            left = [item for item in items[1:] if key(item) <= key(pivot)]
            right = [item for item in items[1:] if key(item) > key(pivot)]
        else:
            left = [item for item in items[1:] if item <= pivot]
            right = [item for item in items[1:] if item > pivot]

        return self.__quick_sort(left, key) + [pivot] + self.__quick_sort(right, key)