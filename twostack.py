#Program to implement two stacks using single array
class twoStacks:
    def __init__(self,n):
        self.size = n
        self.arr = [0]*n
        self.mid = n // 2
        self.top1 = -1
        self.top2 = self.mid - 1
    def push1(self,x):
        if self.top1 == self.mid - 1:
            return
        self.top1 += 1
        self.arr[self.top1] = x
    def push2(self,x):
        if self.top2 == self.size - 1:
            return
        self.top2 += 1
        self.arr[self.top2] = x
    def pop1(self):
        if self.top1 == -1:
            return -1
        ele = self.arr[self.top1]
        self.top1 -= 1
        return ele           
    def pop2(self):
        if self.top2 == self.mid - 1:
            return -1
        ele = self.arr[self.top2]
        self.top2 -= 1
        return ele
if __name__ == '__main__':
    ts = twoStacks(5)
    ts.push1(2)
    ts.push1(3)
    ts.push2(4)
    print(ts.pop1(),end=" ")
    print(ts.pop2(),end=" ")
    print(ts.pop2(),end=" ")