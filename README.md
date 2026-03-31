Many common data structures support insert and pop operations. Insert takes a single argument and adds the supplied value to the data structure. Pop takes no arguments and returns a value that was previously added to the data structure. The popped item is removed from the data structure and that instance of the value cannot be popped again.

Stack: Pops the item most recently inserted.
Queue: Pops the item that was least recently inserted.
Priority Queue: Pops the smallest item inserted.

We want to implement a function that given a trace of insert and pop operations on an initially empty data structure, determines whether the underlying data structure could be a stack (stack), queue (queue), or priority queue (priority).

A trace is a list of tuples where the first value is the name of the operation and the second value is either the argument for insert or the return value from pop.

For example, the following trace logs the insertion of 5, the insertion of 10, and a popped value of 5:

[('insert', 5), ('insert', 10), ('pop', 5)]

In this example, the underlying data structure may be either a queue or priority queue (but not a stack).

[execution time limit] 12 seconds (kt)
[memory limit] 4g