"""Template for the main Python module to be implemented in the Week 9 lab
and as homework. Copy or rename this file to 'lab8.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

This week's task contain implementation tasks as well computational complexity
analysis and completitons of recurrence relations.
"""

student_id1 = "327817086"
student_id2 = "327891958"

# Task 1: Recursive Functions
#
# Implement each of the following functions recursively without
# using any loop or built-in function (except len).

def gcd(a, b):
    """Finds the greatest common divisor between two numbers.

    Params : a, integer
             b, integer 
             such that not a==b==0
    Returns: maximal integer x such that a%x==0 and b%x==0

    For example:
    >>> gcd(3, 0)
    3
    >>> gcd(12, 8)
    4
    >>> gcd(24, 18)
    6

    Function uses Euclid's algorithm implemented recursively.
    """
    """Computes the greatest common divisor using Euclid's algorithm (recursively)."""
    if b == 0:
        return a
    return gcd(b, a % b)


def num_decimal_digits(n):
    """Counts the number of decimal digit of 
    a positive integer.

    Params: non-negative integer n
    Output: number of digits in decimal representation of n

    For example:
    >>> num_decimal_digits(5)
    1
    >>> num_decimal_digits(0)
    1
    >>> num_decimal_digits(10)
    2
    >>> num_decimal_digits(87)
    2
    >>> num_decimal_digits(100)
    3

    """
    
    if n < 10:
        return 1
    return 1 + num_decimal_digits(n // 10)

def binary_search(x, seq, a=None, b=None):
    """Finds index of value in sorted list.
    
    Params : x, any value
             seq, sorted sequence (in non-decreasing order),
             a, optional integer a >= 0  (set to 0 if a==None)
             b, optional integer b <= len(seq)  (set to len(seq) if b==None)
    Returns: index i such that a <= i <=b with seq[i] = x
             or None of no such index exists
    
    For example:
    >>> binary_search(3, range(1, 10))
    2
    >>> binary_search(24, [1, 2, 2, 10, 20, 24, 30, 37, 50])
    5
    >>> binary_search(100, range(100)) is None
    True

    Function runs in O(log n) with n=len(seq) by recursive implementation of
    binary search.
    """
    # initialize a and b on first call
    if a is None:
        a = 0
    if b is None:
        b = len(seq)

    # if interval is empty → not found
    if a >= b:
        return None

    mid = (a + b) // 2

    # value found
    if seq[mid] == x:
        return mid

    # search left half
    elif x < seq[mid]:
        return binary_search(x, seq, a, mid)

    # search right half
    else:
        return binary_search(x, seq, mid + 1, b)


def summation(seq):
    """Sums all elements of a sequence.

    Params : seq, sequence of numbers
    Returns: seq[0] + ... + seq[len(n)-1]

    For example
    >>> summation([1, 4])
    5
    >>> summation([1, -1, 1, -1, 1])
    1
    >>> summation([12, 6, 2, 4])
    24
    >>> summation([])
    0

    """
    """Sums all elements of a sequence recursively."""
    if len(seq) == 0:
        return 0
    return seq[0] + summation(seq[1:])


def palindrome(seq):
    """Checks wether a sequence is a palindrome.

    Params : seq, any sequence
    Returns: True if for all i in range(len(seq))//2, seq[i]==seq[-i];
             otherwise False

    For example:
    >>> palindrome('anna')
    True
    >>> palindrome('python')
    False
    >>> palindrome('')
    True
    >>> palindrome('racecar')
    True
    >>> palindrome('racecars')
    False

    """
    """Checks whether a sequence is a palindrome recursively."""
    # Base cases: empty or single-character sequence
    if len(seq) <= 1:
        return True

    # If first and last elements are not equal → not palindrome
    if seq[0] != seq[-1]:
        return False

    # Recursive check on inner substring
    return palindrome(seq[1:-1])



# Task 2: Disjoint 

def disjoint_direct(lst1, lst2):
    """Checks whether two lists have no element in commmon.

    Params : two lists, lst1 and lst2
    Returns: True if there is no element x such that x in lst1 and x in lst2;
             False otherwise
    
    For example:
    >>> disjoint([1, 2, 3], [4, 5, 6])
    True
    >>> disjoint([1, 2, 3], [3, 4, 5])
    False
    >>> disjoint([3, 1, 2], [4, 8, 5, 7, 3])
    False
    >>> disjoint([1, 2, 3], [])
    True
    >>> disjoint([], [4, 5, 6])
    True
    >>> disjoint([], [])
    True

    The worst-case computational complexity is ...
    where n = len(lst1) + len(lst2) is the combined length of
    both input lists.
    
    This is because...
    """
    """Checks whether two lists have no element in common recursively."""
    # Base case: second list empty → no overlap
    if len(lst2) == 0:
        return True

    # Check first element of lst2
    x = lst2[0]

    # If x is in lst1 → not disjoint
    if x in lst1:
        return False

    # Otherwise check the rest of lst2
    return disjoint_direct(lst1, lst2[1:])


def disjoint(lst1, lst2):
    """Checks whether two lists have no element in commmon.

    Params : lst1, any list
             lst2, any list
    Returns: True if there is no element x such that x in lst1 and x in lst2;
             False otherwise
    
    For example:
    >>> disjoint([1, 2, 3], [4, 5, 6])
    True
    >>> disjoint([1, 2, 3], [3, 4, 5])
    False
    >>> disjoint([3, 1, 2], [4, 8, 5, 7, 3])
    False
    >>> disjoint([1, 2, 3], [])
    True
    >>> disjoint([], [4, 5, 6])
    True
    >>> disjoint([], [])
    True

    The computational complexity of the function for n=len(lst1) + len(lst2) is
    
    - ... in the best case where ...
    - ... in the worst case where ...
    
    because ...
    """
    lst1 = sorted(lst1)
    lst2 = sorted(lst2)
    """Checks whether two lists have no element in common."""
    
    # אם אחת הרשימות ריקה – אין אפשרות לחיתוך → True
    if lst1 == [] or lst2 == []:
        return True
    
    # אם האיבר הראשון של lst1 נמצא ב-lst2 → יש חיתוך → False
    if lst1[0] in lst2:
        return False
    
    # אחרת נמשיך לבדוק את שאר הרשימה של lst1
    return disjoint(lst1[1:], lst2)


# Task 2: Majority Element

def majority_element_direct(seq):
    """Finds the proper majority value in a sequence if it exists.

    Params : any sequence seq
    Returns: value x such that seq.count(x) > len(seq) / 2
             or None if no such value exists

    For example:
    >>> majority_element_direct([1])
    1
    >>> majority_element_direct([1, 2]) is None
    True
    >>> majority_element_direct([1, 2, 1, 3, 1])
    1
    >>> majority_element_direct([1, 2, 1, 3]) is None
    True
    >>> majority_element_direct([]) is None
    True
    
    Assuming the worst case of 

    seq = [o1, o2, ..., oK, x, ... , x] 
    
    where o1, ..., oK are n//2 values distinct from the 
    majority element x, which is repeated n//2+1 times,
    the computational complexity of the function is
    ...
    
    This is because...
    """
    """Finds the proper majority value in a sequence if it exists."""
    
    if seq == []:
        return None

    
    for x in seq:
        if seq.count(x) > len(seq) / 2:
            return x

    return None



def majority_element(seq):
    """Finds the proper majority value in a sequence if it exists.

    Params : any sequence seq
    Returns: value x such that seq.count(x) > len(seq) / 2
             or None if no such value exists

    For example:
    >>> majority_element([1])
    1
    >>> majority_element([1, 2]) is None
    True
    >>> majority_element([1, 2, 1, 3, 1])
    1
    >>> majority_element([1, 2, 1, 3]) is None
    True
    >>> majority_element([]) is None
    True

    Algorithm is based on the key insight: if there is a majority element x of
    whole sequence, it has to be also majority element of one half of the sequence.
    
    This leads to the self-reduction:

    majority(seq) = none      if n == 0
                  = seq[0]      if n == 1
                  = left   if left!=None and seq.count(left) > n/2
                  = right  if right != none and seq.count(right)>n/2
                  = none      otherwise
    
    where left=majority(seq[:n//2]) and right=majority (seq[n//2:])
     

    The computational complexity is ? where
    n = len(seq).

    For n = 2^d for some non-negative integer d
    - The recursion depth is ...
    - The number of calls at depth i ...
    - Each call at depth i receives a sequence of length ...
    - An individual call at depth i (excluding cost of subcalls)
      therefore has cost ...
    - Total cost at depth i is ...
    - Overall cost is ...
    """
    n=len(seq)
    if n==0:
        return None
    if n==1:
        return seq[0]
    left_m= majority_element(seq[:n//2])
    right_m= majority_element(seq[n//2:])
    if left_m==right_m:
        return left_m
    if left_m is not None and seq.count(left_m)>n/2:
        return left_m
    if right_m is not None and seq.count(right_m)>n/2:
        return right_m
    return None

# Task 4: Efficient Max Sum Prefix

def max_sum_prefix(seq):
    """
    Identifies sequence prefix with maxium sum.
    Params : seq, non-empty sequence of numbers
    Returns: non-empty prefix of seq with maximum sum,
             (the shortest in case several prefixes have
             the same sum)
    For example:
    >>> max_sum_prefix([2, -1, 2, -2])
    [2, -1, 2]
    >>> max_sum_prefix([2, -3, 10, -2, -1, 2, -3])
    [2, -3, 10]
    >>> max_sum_prefix([-1, -2, -3])
    [-1]
    >>> max_sum_prefix([1, 2, 3])
    [1, 2, 3]
    
    The function's computational complexity is O(n^2) in the best and the worst case.
    This is because in each iteration the function computes sum(seq[:i+1]),
    which costs O(i) time, and doing that for all prefixes results in:
    1 + 2 + ... + n = O(n²)
    """
    res = seq[:1]                    # O(1)
    for i in range(2, len(seq)+1):   # ?
        if sum(res) < sum(seq[:i]):  # ?
            res = seq[:i]            # ?
    return res                       # O(1)


def max_sum_prefix_linear(seq):
    """Identifies sequence prefix with maxium sum.
    
    Params : seq, non-empty sequence of numbers
    Returns: non-empty prefix of maximum sum
             (the shortest in case several prefixes have the same sum)

    For example:
    >>> max_sum_prefix([2, -1, 2, -2])
    [2, -1, 2]
    >>> max_sum_prefix([2, -3, 10, -2, -1, 2, -3])
    [2, -3, 10]
    >>> max_sum_prefix([-1, -2, -3])
    [-1]
    >>> max_sum_prefix([1, 2, 3])
    [1, 2, 3]

    The functions computational complexity is O(n) in the best
    and in the worst case because it performs a single linear scan over the input sequence
    
    """
    """Identifies sequence prefix with maximum sum."""

    max_sum = seq[0]
    current_sum = 0
    best_index = 0

    for i in range(len(seq)):
        current_sum += seq[i]
        if current_sum > max_sum:
            max_sum = current_sum
            best_index = i

    return seq[:best_index + 1]


if __name__=='__main__':
    import doctest
    doctest.testmod(verbose=True)