#!/usr/bin/env python3

class Book:
    def __init__(self, title, page_count):
        self.title = title #input(f"Enter title of book: ")
        self.page_count = page_count #input(f"Enter page count for {self.title}: ")
        
    #getter for page_count that allows us to look at the page_count without changing it
    @property
    def page_count(self):
        return self._page_count
    
    #setter checks if page_count is an integer, if not prints "page_count must be an integer"
    @page_count.setter
    def page_count(self, value):
        try:
            self._page_count = int(value)
        except ValueError:
            print('page_count must be an integer')
    
    #method(function) that prints a message when called    
    def turn_page(self):
        print(f"Flipping the page...wow, you read fast!")
