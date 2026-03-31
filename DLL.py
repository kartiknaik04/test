class Dnode:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
        self.head.prev=None

class DLL:
    def __init__(self):
        self.head=None
        self.tail=None
        self.prob=None
    
    def append(self,data):
        newNode=Dnode(data)
        if self.head is None:
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail=newNode

    #TRAVERSAL
    def traversal(self):
        curnode=self.head
        while curnode is not None :
            print(curnode.data,end=" ")
            curnode=curnode.next

    #FORWORD SEARCH
    def F_search(self,target):
        curnode=self.head
        while curnode is not None and target != curnode.data:
            curnode=curnode.next
        return curnode is not None
    
    #REVERSE SEARCH
    def R_search(self,target):
        curnode=self.tail
        while curnode is not None and target != curnode.data:
            curnode=curnode.prev
        return curnode is not None
    
    #PROB SEARCH
    def P_search(self,target):
        if self.head is None:
            return False
        if self.prob is None:
            self.prob=self.head
        if self.prob.data == target:
            return True
        while target < self.prob.data and self.prob.prev is not None:
            self.prob=self.prob.prev
        while target > self.prob.data and self.prob.prev is not None:
            self.prob=self.prob.next
        if self.prob.data == target:
            return True
    
    #DELETE
    def delete(self, target):
        ndelete = False

        if curnode is None:
            ndelete= False
        curnode = self.head

        if curnode.data == target:
            self.head = curnode.next
            self.head.p


        # if curnode.data == target:
        #     self.head = curnode.next
        #     if self.head is not None:
        #         self.head.prev = None
        #     else:
        #         self.tail = None
        #     ndelete= True


        # while curnode is not None:
        #     if curnode.data == target:
        #         if curnode.next is None:  
        #             self.tail = curnode.prev
        #             if self.tail is not None:
        #                 self.tail.next = None
        #         else: 
        #             curnode.prev.next = curnode.next
        #             curnode.next.prev = curnode.prev
        #         ndelete = True
        #         break
        #     curnode = curnode.next

        # return ndelete

            

 
def main():
    lst1=DLL()
    ls1=[10,20,50,30,60,10]
    for x in ls1:
        lst1.append(x)
    lst1.traversal()
    n=int(input("\nENTER A TARGET TO DELETE:"))
    if lst1.delete(n):
        print("TARGET IS DELETED")
    else:
        print("TARGET IS BOT FOUND")
    lst1.traversal()

main()    
    
