class OrderedStream:

    def __init__(self, n: int):
        self.n = n
        self.store = [""] * n
        self.ptr = 1

        
    def insert(self, idKey: int, value: str) -> list[str]:
        self.store[idKey -1] = value
        chunk = []

        while self.ptr <= self.n and self.store[self.ptr - 1] != "":
            chunk.append(self.store[self.ptr -1])
            self.ptr += 1

        return chunk


        


# Your OrderedStream object will be instantiated and called as such:
# obj = OrderedStream(n)
# param_1 = obj.insert(idKey,value)
