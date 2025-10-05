"""
CMPS 6100  Lab 5
Author: Morgan Lyon
"""

## imports
from stack import Stack

def are_parentheses_matched(string):
    st = Stack()
    for ch in string:
        if ch == '(':
            st.push(ch)
        elif ch == ')':
            if st.is_empty():
                return False
            st.pop()
    return st.is_empty()