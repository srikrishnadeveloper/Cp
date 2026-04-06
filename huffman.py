import heapq

class Node:
    def __int__(self,ch,freq):
        self.ch = ch
        self.freq = freq
        self.left =self.right = 0
    def __lt__(self, other):
        return self.freq<other.freq

def build_huffman(chars,freqs):
    heap = []
    for i in range(len(chars)):
        heapq.heappush(heap,Node(chars,freqs))
    while len(heap)>1:
        r = heapq.heappop
        l = heapq.heappop
        new  = Node(None,r.freq+l.freq)
        new.left = l
        new.right =r
        heapq.heappush(heap,new)

    return heap[0]

def printCode(root,code=""):
    if root:
        if root.ch:
            print(root.ch,":",code)
        print(root.left,":",code+"0")
        print(root.right,":",code+"1")

chars = input("enter symbols:").split
freqs = list(map(int,input("Enter frequencies").split()))
root = build_huffman(chars,freqs)
printCode(root)
# # -------- INPUT ----------
# chars = input("Enter symbols: ").split()
# freqs = list(map(int, input("Enter frequencies: ").split()))

# # -------- OUTPUT ----------
# root = huffman(chars, freqs)
# printCode(root)

# import heapq

# class Node:
#     def __init__(self, ch, freq):
#         self.ch = ch
#         self.freq = freq
#         self.left = self.right = None

#     def __lt__(self, other):
#         return self.freq < other.freq


# def huffman(chars, freqs):
#     heap = []

#     for i in range(len(chars)):
#         heapq.heappush(heap, Node(chars[i], freqs[i]))

#     while len(heap) > 1:
#         l = heapq.heappop(heap)
#         r = heapq.heappop(heap)

#         new = Node(None, l.freq + r.freq)
#         new.left = l
#         new.right = r

#         heapq.heappush(heap, new)

#     return heap[0]


def printCode(root, code=""):
    if root:
        if root.ch:
            print(root.ch, ":", code)
        printCode(root.left, code + "0")
        printCode(root.right, code + "1")


# -------- INPUT ----------
chars = input("Enter symbols: ").split()
freqs = list(map(int, input("Enter frequencies: ").split()))

# -------- OUTPUT ----------
root = huffman(chars, freqs)
printCode(root)