#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        self.size = size
        self.price = price
    #getter for size that allows us to look at the size without changing it    
    @property
    def size(self):
        return self._size
    
    #setter for size that validates allowed sizes
    @size.setter
    def size(self, value):
        allowed_sizes = ["Small", "Medium", "Large"]
        if value.title() in allowed_sizes:
            self._size = value.title()
        else:
            print("size must be Small, Medium, or Large")
        
    #method(function) that prints a message when called
    def tip(self):  
        #u2019 is code for curly apostrophe since the single quote was causing an error
        print("This coffee is great, here\u2019s a tip!")
        self.price += 1  