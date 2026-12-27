# Below is the interface for Iterator, which is already defined for you.
#
# class Iterator:
#     def __init__(self, nums: List[int]):
#         Initializes an iterator object to the beginning of a list.
#
#     def hasNext(self) -> bool:
#         Returns true if the iteration has more elements.
#
#     def next(self) -> int:
#         Returns the next element in the iteration.

class PeekingIterator:
    def __init__(self, iterator: Iterator):
        self.it = iterator
        self.b = None

    def peek(self) -> int:
        if self.b is not None:
            return self.b
        self.b = self.it.next()
        return self.b

    def next(self) -> int:
        if self.b is not None:
            a=self.b
            self.b = None
            return a
        return self.it.next()
        

    def hasNext(self) -> bool:
        return self.b is not None or self.it.hasNext()
        


# Your PeekingIterator object will be instantiated and called as such:
# iter = PeekingIterator(Iterator(nums))
# while iter.hasNext():
#     val = iter.peek()   # Get the next element but not advance the iterator.
#     iter.next()         # Should return the same value as [val].
