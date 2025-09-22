import math


class MaxIntHeap:
    def __init__(self):
        self.heap: list[int] = [None]
        self.last_index: int = 0

    def heapify(self, index: int) -> None:
        if self.invalid_index(index) or self.is_empty():
            return

        left_index: int = index * 2
        right_index: int = index * 2 + 1

        largest_index = index

        if not self.invalid_index(left_index) and self.heap[left_index] > self.heap[index]:
            largest_index = left_index
        if not self.invalid_index(right_index) and self.heap[right_index] > self.heap[index]:
            largest_index = right_index

        self.heap[index], self.heap[largest_index] = self.heap[largest_index], self.heap[index]
        self.heapify(math.floor(index / 2))

    def re_balance(self) -> bool:
        N: int = self.last_index + 1
        if N <= 1:
            # print("No elements present in heap. Nothing to rebalance")
            return False
        for i in range (math.floor(N / 2), 0, -1):
            self.heapify(i)
        return True

    def is_empty(self):
        return self.last_index == 0

    def enqueue(self, val: int):
        self.heap.append(val)
        self.last_index += 1
        self.re_balance()

    def dequeue(self):
        if self.is_empty():
            print("Heap is empty")
            return
        element: int = self.heap[1]
        self.heap[1] = self.heap[self.last_index]
        self.last_index -= 1
        self.re_balance()
        return element

    def delete_node(self, val: int) -> bool:
        delete_count: int = 0
        while True:
            index: int = 0
            for i in range(1, len(self.heap)):
                if self.heap[i] == val:
                    index = i
                    break
            if self.is_empty():
                print(f"{val} not present in heap")
                return delete_count > 0
            self.heap[index], self.heap[len(self.heap)] = self.heap[len(self.heap)], self.heap[index]
            delete_count += 1

    def invalid_index(self, index):
        return index == 0 or index >= self.last_index + 1


def test_max_int_heap():
    input_array: list = [1, 4, 3, 7, 8, 9, 10]
    max_int_heap: MaxIntHeap = MaxIntHeap()
    for num in input_array:
        max_int_heap.enqueue(num)
    print("Max Int Heap Test Success? ", max_int_heap.heap == [None, 10, 7, 9, 1, 4, 3, 8])

    print("Deque should result in array in descending order: ")
    while not max_int_heap.is_empty(): # 10, 9, 8, 7, 4, 3, 1
        print(max_int_heap.dequeue())

if __name__ == '__main__':
    test_max_int_heap()




