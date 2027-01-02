# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = [] #Stores node.val, index, node 
        for index, node in enumerate(lists): # gives us position we at and node is the head node of Link list
            if node is not None: # in case list is empty (not head nnode to add)
                # node.val lets the heap order nodes by smallest value.
                # index breaks ties when two nodes have the same value.
                # node gives us the actual linked-list node so we can attach it and access node.next.
                heapq.heappush(heap, (node.val, index, node))

        dummy = ListNode(0) # temp starting node
        tail = dummy # tracks the last node 

        while heap: # process while we have a node
            # remove smallest value
            # val = small avaliable node val
            # index = original lsit index 
            # node is linked list node we need to attach
            value, index, node = heapq.heappop(heap)

            # add to the linked list
            tail.next = node

            # move tail forward so it points to new last node
            tail = node

            # node.next exists when there is another candiate node
            if node.next is not None:
                # reuse same node.next because it is a part of the same list 
                # used as tie breaker when heap values are equal
                heapq.heappush(heap, (node.next.val, index, node.next))
        return dummy.next