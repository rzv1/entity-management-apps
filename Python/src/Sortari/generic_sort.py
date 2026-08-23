from functools import cmp_to_key

class GenericSort:
    def __init__(self, key=None, reverse=False, cmp=None):
        """
        Initializeaza clasa de baza
        """
        self.key = key
        self.reverse = reverse
        self.cmp = cmp

    def apply_cmp_and_reverse(self, items):
        """
        Aplica functia key si gestioneaza parametrii reverse si cmp
        """
        if self.cmp is not None:
            key = cmp_to_key(self.cmp)
            items = sorted(items, key=key)

        if self.reverse:
            items.reverse()

        return items