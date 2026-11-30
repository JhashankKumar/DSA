# Remove Nth Node From End of List

"""
Given the head of a linked list, remove the nth node from the end of the list and return its head.

Example 1:
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]

Example 2:
Input: head = [1], n = 1
Output: []

Example 3:
Input: head = [1,2], n = 1
Output: [1]
 
Constraints:
The number of nodes in the list is sz.
1 <= sz <= 30
0 <= Node.val <= 100
1 <= n <= sz
"""

"""
Approach:
1. Use two pointers, fast and slow, both initialized to the head of the linked list.
2. Move the fast pointer n steps ahead in the list.
3. If the fast pointer reaches the end of the list (i.e., fast is None), then the head node is the one to be removed. Return head.next.
4. Move both fast and slow pointers one step at a time until the fast pointer reaches the end of the list. The slow pointer will be pointing to the node just before the one to be removed.
5. Update the next pointer of the slow node to skip the nth node from the end (i.e., slow.next = slow.next.next).
6. Return the head of the modified linked list.
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def removeNthFromEnd(head: ListNode, n: int) -> ListNode:
    fast = head
    slow = head

    # Move fast pointer n steps ahead
    for _ in range(n):
        fast = fast.next

    # If fast is None, we need to remove the head node
    if not fast:
        return head.next

    # Move both pointers until fast reaches the end
    while fast.next:
        fast = fast.next
        slow = slow.next

    # Remove the nth node from the end
    slow.next = slow.next.next

    return head

if __name__ == "__main__":
    # Example usage
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    n = 2
    new_head = removeNthFromEnd(head, n)
    
    # Print the modified linked list
    current = new_head
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Indicate the end of the list