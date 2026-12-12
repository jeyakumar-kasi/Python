
"""
Implement a queue that sorts items by a given priority and always returns
the item with the highest priority on each pop operation.
"""


import heapq

class PriorityQueue:
    def __init__(self):
        self._queue = []
        self._index = 0

    def push(self, item, priority):
        heapq.heappush(self._queue, (-priority, self._index, item)) # Based on first param in this tuple it will sort. (i.e "-priority" here.)
        self._index += 1

    def pop(self):
        return heapq.heappop(self._queue)
    

class Item:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return "Item({!r})".format(self.name)
    

q = PriorityQueue()
q.push(Item("foo"), 1)
q.push(Item('bar'), 5)
q.push(Item('JK'), 2)
q.push(Item('spam'), 4)
q.push(Item('grok'), 1)

while True:
    try:
        print(q.pop())
    except:
        break




"""
O/p:
(-5, 1, Item('bar'))
(-4, 3, Item('spam'))
(-2, 2, Item('JK'))
(-1, 0, Item('foo'))
(-1, 4, Item('grok'))
"""