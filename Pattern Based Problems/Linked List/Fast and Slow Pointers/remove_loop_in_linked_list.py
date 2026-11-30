# Remove Loop in Linked List
"""
Given a linked list, remove the loop in it if present.

example 1:
Input: head = [1,2,3,4,5], pos = 2
Output: [1,2,3,4,5]
Explanation: There is a loop in the linked list, where the tail connects to the 2nd node (0-indexed). 
After removing the loop, the linked list becomes linear.  

example 2:
Input: head = [1,2,3,4,5], pos = -1
Output: [1,2,3,4,5]
Explanation: There is no loop in the linked list. The linked list remains unchanged.
Constraints:
The number of the nodes in the list is in the range [0, 104].
-105 <= Node.val <= 105
Follow up: Can you solve it using O(1) (i.e. constant) memory?
"""

"""
Approach:
1. Use two pointers, slow and fast, both initialized to the head of the linked list.
2. Move the slow pointer one step at a time and the fast pointer two steps at a time.
3. If there is a cycle in the linked list, the fast pointer will eventually meet the slow pointer. If the fast pointer reaches the end of the list (i.e., fast or fast.next is None), then there is no cycle.
4. If a cycle is detected, initialize a pointer to the head of the linked list and move both pointers one step at a time until they meet. The meeting point is the start of the loop.
5. To remove the loop, traverse the loop until you reach the node just before the start of the loop and set its next pointer to None.
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def removeLoop(head):
    slow = head
    fast = head

    # Step 1: Detect loop using Floyd's Cycle Detection Algorithm
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            break
    else:
        # No loop detected
        return head

    # Step 2: Find the start of the loop
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    # Step 3: Remove the loop
    loop_start = slow
    ptr = loop_start
    while ptr.next != loop_start:
        ptr = ptr.next
    ptr.next = None  # Remove the loop

    return head


if __name__ == "__main__":
    # Create a linked list with a loop: 1 -> 2 -> 3 -> 4 -> 5 -> 3 (loop)
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    head.next.next.next.next.next = head.next.next  # Create a loop

    # Remove the loop
    removeLoop(head)

    # Print the linked list after removing the loop
    current = head
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Output: 1 -> 2 -> 3 -> 4 -> 5 -> None
