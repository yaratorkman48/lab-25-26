

from typing import Collection, Sequence

# Task 1: Bug identification and correction

def max_sum_prefix_buggy(seq):
    """Identifies sequence prefix with maxium sum.
    
    Params : seq, non-empty sequence of numbers
    Returns: non-empty prefix of maximum sum
             (the shortest in case several prefixes have the same sum)

    For example:
    >>> max_sum_prefix_buggy([2, -1, 2, -2])
    [2, -1, 2]
    >>> max_sum_prefix_buggy([2, -3, 10, -2, -1, 2, -3])
    [2, -3, 10]
    >>> max_sum_prefix_buggy([-1, -2, -3])
    [-1]
    >>> max_sum_prefix_buggy([1, 2, 3])
    [1, 2, 3]
    """
    res = seq[:1]                    
    for i in range(2, len(seq)):     # the role of i is to run over all possible prefix upper bounds
        if sum(res) < sum(seq[:i]):  # the largest valid upper bound is n = len(seq), hence the 
            res = seq[:i]            # range for i is too short by 1
    return res

def max_sum_prefix(seq):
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
    """
    res = seq[:1]                    
    for i in range(2, len(seq)+1):
        if sum(res) < sum(seq[:i]):
            res = seq[:i]
    return res                

def binary_search_buggy(x, seq, a=None, b=None):
    """
    >>> binary_search_buggy(2, [1, 2, 3, 4])
    1
    >>> binary_search_buggy(3, [1, 2, 3, 4])
    2
    >>> binary_search_buggy(3, [1, 2, 3, 4, 5])
    2
    >>> binary_search_buggy(3.5, [1, 2, 3, 4]) is None
    True
    """
    a = a or 0
    b = b or len(seq)-1
    if a > b:
        return None
    
    c = (a+b)//2
    if seq[c] == x:
        return c
    
    if seq[c] < x:
        return binary_search_buggy(x, seq, c, b)
    return binary_search_buggy(x, seq, a, c)

def binary_search(x, seq, a=None, b=None):
    """
    >>> binary_search(2, [1, 2, 3, 4])
    1
    >>> binary_search(3, [1, 2, 3, 4])
    2
    >>> binary_search(3, [1, 2, 3, 4, 5])
    2
    >>> binary_search(3.5, [1, 2, 3, 4]) is None
    True
    """
    a = a or 0
    b = b or len(seq)-1
    if a > b:
        return None
    
    c = (a+b)//2
    if seq[c] == x:
        return c
    elif seq[c] < x:
        return binary_search(x, seq, c+1, b)
    else:
        return binary_search(x, seq, a, c-1)


def second_largest_buggy(coll: Collection):
    """Find the second largest element of a collection.

    Params : coll, collection with at least two distinct values
    Returns: value v in coll such that there is exactly one value
             w > v such that w also in coll
    
    >>> second_largest_buggy([1, 2, 4, 3])
    3
    >>> second_largest_buggy([2, 2, 1])
    1
    >>> second_largest_buggy({1, 2, 3})
    2
    """
    largest = max(coll[0], coll[1])
    second_largest = min(coll[0], coll[1])
    for i in range(2, len(coll)):
        if coll[i] > largest:
            second_largest = largest
            largest = coll[i]
        elif coll[i] > second_largest:
            second_largest = coll[i]
    return second_largest

def second_largest(coll: Collection):
    """Find the second largest element of a collection.

    Params : coll, collection with at least two distinct values
    Returns: value v in coll such that there is exactly one value
             w > v such that w also in coll

    For example:
    >>> second_largest([1, 2, 4, 3])
    3
    >>> second_largest([2, 2, 1])
    1
    >>> second_largest({1, 2, 3})
    2

    The computational complexity of the function is O(n), i.e.,
    it does not sort the input collection.
    """
    largest = None
    second_largest = None
    for x in coll:
        # INV1: second_largest is not None implies largest is not None
        # INV2: if largest is not None then it is the max of all x iterated over so far
        # INV3: if second_largest is not None then second_largest < largest
        if largest is None:
            largest = x
        elif x > largest:
            second_largest = largest
            largest = x
        elif second_largest is None and x<largest or None !=second_largest < x:
            second_largest = x
    return second_largest

# Task 2: Decomposition

from string import ascii_lowercase, ascii_uppercase, ascii_letters, \
                   digits, punctuation

def consecutive_free_seats_monolithic(seats, group_size):
    """Finds list of available consecutive seats for group.

    Params: seats, list of lists of bools representing where
              each outer list represents rows of seats in cinema (from front to back)
              and each inner list represents seat booking status (1 if booked, 0 if free)

    Returns: a list of ticket strings (e.g. ['2A', '2B']) 
             represensing  consecutive block of group_size seats as far back in
             where rows are 1-based and seats in rows are letters (A, B, C...);
             or None if no free block of sufficient size exists.

    >>> hall = [
    ...     [1, 1, 0, 0, 1],
    ...     [1, 0, 0, 0, 1], 
    ...     [0, 1, 1, 0, 0]
    ... ]
    >>> consecutive_free_seats_monolithic(hall, 2)
    ['3D', '3E']
    >>> consecutive_free_seats_monolithic(hall, 3)
    ['2B', '2C', '2D']
    >>> print(consecutive_free_seats_monolithic(hall, 4))
    None
    """
    letters = ascii_uppercase # 'ABC...'
    
    for row_idx in range(len(seats)-1, -1, -1):
        row = seats[row_idx]
            
        for seat_idx in range(len(row) - group_size + 1):
            is_blocked = False
            for k in range(group_size):
                if row[seat_idx + k] == 1:
                    is_blocked = True
                    break
            
            if not is_blocked:
                # convert found seats to ticket strings
                tickets = []
                for k in range(group_size):
                    # Convert row index to string (1-based)
                    row_str = str(row_idx + 1)
                    # Convert seat index to letter
                    seat_letter = letters[seat_idx + k]
                    tickets.append(row_str + seat_letter)
                return tickets
                
    return None

def all_free(seats):
    for s in seats:
        if s > 0: return False
    return True

def consecutive_free_in_row(row, group_size):
    for i in range(len(row)-group_size):
        seats = row[i:i+group_size]
        if all_free(seats):
            return seats
    return None

def to_seat_strings(row_idx, seats):
    res = []
    for seat_idx in seats:
        row_str = str(row_idx + 1)
        seat_letter = ascii_uppercase[seat_idx]
        res.append(row_str+seat_letter)
    return res

def consecutive_free_seats(theatre, group_size):
    """Finds list of available consecutive seats for group.

    Params: theatre, list of lists of bools representing where
              each outer list represents rows of seats in cinema (from front to back)
              and each inner list represents seat booking status (1 if booked, 0 if free)

    Returns: a list of ticket strings (e.g. ['2A', '2B']) 
             represensing  consecutive block of group_size seats as far back in
             where rows are 1-based and seats in rows are letters (A, B, C...);
             or None if no free block of sufficient size exists.

    >>> hall = [
    ...     [1, 1, 0, 0, 1],
    ...     [1, 0, 0, 0, 1], 
    ...     [0, 1, 1, 0, 0]
    ... ]
    >>> consecutive_free_seats_monolithic(hall, 2)
    ['3D', '3E']
    >>> consecutive_free_seats_monolithic(hall, 3)
    ['2B', '2C', '2D']
    >>> print(consecutive_free_seats_monolithic(hall, 4))
    None
    """    
    for row_idx in range(len(theatre)-1, -1, -1):
        row = theatre[row_idx]
        seats = consecutive_free_in_row(row, group_size)
        if seats is not None:
            return to_seat_strings(row_idx, seats)
    return None

def is_strong_password_monolithic(password:str, min_chars=8, needs_upper=True, 
                       needs_lower=True, needs_digit=True, 
                       needs_special=True):
    """Determines whether candidate password satisfies set of criteria.
    
    Params: password, string representing the candidate password
            min_chars, positive int, minimum number of required characters (default 8)
            needs_upper, bool, whether password needs an upper case letter (default True)
            needs_lower, bool, whether password needs a lower case letter (default True)
            needs_digit, bool, whether password needs a digit (default True)
            needs_special, bool whether password needs to contain a special character (default True)

    Returns: True if password satisfies all required criteria, False otherwise.

    For example:
    >>> is_strong_password_monolithic('password')
    False
    >>> is_strong_password_monolithic('PASSWORD123!')
    False
    >>> is_strong_password_monolithic('PASSWORD123!', needs_lower=False)
    True
    >>> is_strong_password_monolithic('Password123!')
    True
    >>> is_strong_password_monolithic('my2ndPasswordIsStrong', 12)
    False
    >>> is_strong_password_monolithic('my_2nd_password_is_STRONG', 12)
    True
    >>> is_strong_password_monolithic('my2ndPasswordIsStrong', 12, needs_special=False)
    True
    """
    if len(password) < min_chars:
        return False
    
    if needs_digit:
        has_digit = False
        for char in password:
            if char.isdigit():
                has_digit = True
                break
        if not has_digit:
            return False
    
    if needs_upper:
        has_upper = False
        for char in password:
            if char.isupper():
                has_upper = True
        if not has_upper:
            return False
        
    if needs_lower:
        has_lower = False
        for char in password:
            if char.islower():
                has_lower = True
        if not has_lower:
            return False
    
    if needs_special:
        special_chars = punctuation
        has_special = False
        for char in password:
            if char in special_chars:
                has_special = True
                break
                
        return has_special
    
    return True

def contains_any(password, chars):
    for char in password:
        if char in chars:
            return True
    return False

def is_strong_password(password, min_chars=8, 
                       required_charsets={digits, 
                                          ascii_lowercase, 
                                          ascii_uppercase,
                                          punctuation}):
    """Determines whether candidate password satisfies set of criteria.
    
    Params: password, string representing the candidate password
            required_charsets, set of strings, from each of which the
               string is required to contain at least one character
               (default lower case, uper case, digits, and 
               punctuation character)

    Returns: True if password satisfies all required criteria,
        False otherwise.

    For example:
    >>> is_strong_password('password')
    False
    >>> is_strong_password('PASSWORD123!')
    False
    >>> up_dig_spec = {ascii_uppercase, digits, punctuation}
    >>> is_strong_password('PASSWORD123!', 8, up_dig_spec)
    True
    >>> is_strong_password('Password123!')
    True
    >>> is_strong_password('my2ndPasswordIsStrong', 12)
    False
    >>> is_strong_password('my_2nd_password_is_STRONG', 12)
    True
    >>> up_low_spec = {ascii_uppercase, ascii_lowercase, digits}
    >>> is_strong_password('my2ndPasswordIsStrong', 12, up_low_spec)
    True
    """
    if len(password) < min_chars:
        return False
    
    for char_set in required_charsets:
        if not contains_any(password, char_set):
            return False
    return True

# Task 3: Longest Increasing Subsequence

def greater_than(x, lst):
    """Filters out all elements of lst not greater than given value.
    
    Params : x, float
             lst, list of floats
    Returns: list that contains all element of lst in same order
             except those not greater than x

    For example:
    >>> greater_than(3, list(range(6)))
    [4, 5]
    """
    res = []
    for y in lst:
        if y > x:
            res.append(y)
    return res

def longest_increasing_subseq(lst):
    """Finds longest increasing subsequence of list.
    
    Params : lst, list of floats
    Returns: longest list res such that
             - res = [lst[i0], ..., lst[iK-1]]
             - i0 < ... < iK-1
             - lst[i0] < lst[i2] < ... < lst[iK1]
            
    For example:
    >>> longest_increasing_subseq([1, 3, 2])
    [1, 3]
    >>> longest_increasing_subseq([3, 1, 2, 2, 4, 1, 2])
    [1, 2, 4]
    >>> longest_increasing_subseq([1, 4, 8, 2, 5, 7, 3, 6, 9])
    [1, 4, 5, 7, 9]

    Let greater_than(x, lst) be the list of all elements of list lst that are
    greater than x (in the same order as in lst).

    The implementation is based on the self-reduction:

    lis(lst) = lst               if n <= 1
             = best_wo_first     if len(best_wo_first) > len(best_with_first)
             = best_with_first   otherwise
    
    where best_with_first = lst[0] + lis(greater_than(lst[0], lst[1:]))
          best_wo_first = lis(lst[1:])

    The computational complexity is at least O(2^n) in the worst-case
    because even for input lst=[1, ..., n] the number of subcalls is
    2^n.
    """
    if len(lst) <= 1:
        return lst
    
    longest_with_first = [lst[0]] + longest_increasing_subseq(greater_than(lst[0], lst[1:]))
    longest_without_first = longest_increasing_subseq(lst[1:])

    if len(longest_with_first) >= len(longest_without_first):
        return longest_with_first
    else:
        return longest_without_first


# Task 3: 

def minsum_start_inefficient(seq: Sequence[float], k: int) -> int:
    """Identifies subsequence of presribed length with smallest
    sum.

    Params : seq, sequence of floats (of length n)
             k, subsequence length such that k<=n
    Returns: int i with 0 < i <= n-k such that seq[i:i+k] has
             the smallest sum across all slices of seq of length k

    Has no side effects on lists and in case of ties, returns the 
    smallest index with the described property.

    For example:
    >>> minsum_start_inefficient([50, 100, 10, 50, 200], 2)
    2
    >>> minsum_start_inefficient([0, 1, 0], 2)
    0

    The complexity of the function in n and k is O(k(n-k)),
    which, if we set, e.g., for k=n//2, is O(n^2).
    """
    best_i, best_sum = 0, sum(seq[:k])          # O(k)
    for i in range(len(seq)-k):                 # O(n-k)
        sum_from_i = sum(seq[i: i+k])           # O((n-k)k)
        if sum_from_i < best_sum:               # O(n-k)
            best_i, best_sum = i, sum_from_i    # O(n-k)
    return best_i                               # O(1)


def minsum_start(seq: Sequence[float], k: int) -> int:
    """This is an alternative implementation of minsum_start.
    It has the same specification.
    
    For example it also satisfies:
    >>> minsum_start([50, 100, 10, 50, 200], 2)
    2
    >>> minsum_start([0, 1, 0], 2)
    0

    The complexity of the function in n and k is O(n-k),
    which, if we set n=k//2, is O(n).

    The correctness of the algorithm can be seen from
    the loop invariant: sum_from_i == sum(seq[i: i+k])
    which holds after the first two rows of the loop
    body have been executed in every iteration of the
    loop.
    
    In other words sum_from_i correctly maintains the
    sum of elements in a k-element "sliding window".
    """
    best_i = 0                                 # O(1)
    best_sum = sum_from_i = sum(seq[:k])       # O(k)
    for i in range(1, len(seq)-k):             # O(n-k)
        sum_from_i += seq[i+k-1]               # O(n-k)
        sum_from_i -= seq[i-1]                 # O(n-k)
        # INV: sum_from_i == sum(seq[i: i+k])
        if sum_from_i < best_sum:              # O(n-k)
            best_i, best_sum = i, sum_from_i   # O(n-k)
    return best_i                              # O(1)



if __name__=='__main__':
    import doctest
    doctest.testmod()
