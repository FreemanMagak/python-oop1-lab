#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in ["small", "medium", "large"]:
            self._size = value
        else:
            print("Size must be Small, Medium, or Large")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value >= 0:
            self._price = value
        else:
            print("Price must be a positive value")

    def tip(self):
        print("This coffee is great, here's a tip!")
        self.price += 1.00