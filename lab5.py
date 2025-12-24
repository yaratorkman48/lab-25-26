"""Template for the main Python module to be implemented in the Week 5 lab
and as homework. Copy or rename this file to 'lab5.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

When running this module as a script, it will run all the provided examples
of function calls in the docstrings as test cases and produce a summary
for how many of those test cases the function implementation behave as 
expected. Note that as part of your work on this week's task, you will add
more test cases (and function definitions) to this module. 

In many cases, the heads and docstrings of functions are already given but
the body of the function contains only a single 'pass' statement. Replace
this statement with a correct function definition. The statement does
nothing and is only there because function bodies cannot be empty in Python.
Providing the 'pass' statement allows you to already run the file as a
script with only a part of the functions implemented."""

student_id1 = "327891958"
student_id2 = "327817086"

# Task 1: Argument Search and Selection Sort
#
# Add a correct implementation in place of the pass statement of argmin
# Extend the docstring of argmin and selection_sort by probiding (further)
# examples.

def argmin(seq):
    """Returns the first index where a sequences has its minimum value.

    Input : Non-empty sequence of mutually comparable elements
    Output: Smallest index i such that seq[i]<=seq[j] for all j in range(n)
            
    For example:
    >>> argmin([3, 1, 4, 1, 5, 9, 2])
    1
    >>> argmin(['d', 'a', 'c', 'b'])
    1
    >>> argmin([10, 20, 5, 5, 15])
    2
    >>> argmin([100, 20, 50, 10, 90])
    3
    """
    min_index = 0
    for j in range(1 , len(seq)):
        if seq[j] < seq[min_index]:
            min_index = j
    return min_index

def selection_sort(lst):
    """Sorts a list via algorithm Selection Sort.

    List is sorted in-place.

    Parameters : lst, list of comparable elements
    Side-Effect: lst permuted (re-ordered) such that
                 lst[i] <= lst[i+1] for i in range(n-1)

    For example:
    >>> lst1 =[20,30,10,40]
    >>> selection_sort(lst1)
    >>> lst1
    [10, 20, 30, 40]
    >>> lst2 = ['d', 'a', 'c', 'b']
    >>> selection_sort(lst2)
    >>> lst2
    ['a', 'b', 'c', 'd']
    >>> lst3 = [5, -3, -8, 1, 8, 0]
    >>> selection_sort(lst3)
    >>> lst3
    [-8, -3, 0, 1, 5, 8]
    """
    for i in range(len(lst)):
        j = argmin(lst[i:]) + i
        lst[i], lst[j] = lst[j], lst[i]
# Task 2: Problem solving via sorting

def lab_grade(lst):
    """Computes the overall lab grade of a student based on her individual
    lab grades.

    Input : List of grades (lst)
    Output: Mean value of all but the two lowest grades

    For example:
    >>> lab_grade([100, 100, 0, 75, 75, 50, 45, 100, 90, 75, 100, 75])
    84
    """
    sorted_lst = sorted(lst)
    lab_grades = sorted_lst[2:]
    return sum(lab_grades) // len(lab_grades)  
    
def median(seq):
    """Computes the median value of a sequence of numbers.

    Params : seq, a sequence of numbers
    Returns: the smallest value m such that at least half of the given numbers
             are less or equal to m

    For example:    
    >>> median([3, 10, 4])
    4
    >>> median([-10, -20, 50, 1000])
    -10
    >>> median([-1, 1])
    -1
    >>> median([-1, -1, 2])
    -1
    >>> median([1])
    1
    """
    sorted_seq = sorted(seq)
    mid_index = ((len(sorted_seq)) - 1) // 2
    return sorted_seq[mid_index]
    
def is_permutation(seq1, seq2):
    """Tests if one sequence is a permutation of another.

    Params : seq1, any sequence
             seq2, any sequence
    Returns: True if seq1 is a permutation of seq1, False otherwise .

    For example:
    >>> is_permutation([1, 2, 3], [3, 2, 1])
    True
    >>> is_permutation('abc', 'cab')
    True
    >>> is_permutation('aabc', 'cab')
    False
    >>> is_permutation('abc', 'ccab')
    False
    >>> is_permutation('aabc', 'ccab')
    False
    >>> is_permutation(range(100), range(99, -1, -1))
    True
    """
    return sorted(seq1) == sorted(seq2)

# Task 3: Specifications 
#
# Add the detailed input/output description as well a correct function body
# for each of the functions

def is_ordering(lst):
    """Checks whether an input list represents a permutation.

    Params : lst, list of integers
    Returns: True if lst is a permutation of the integers
             0, 1, ..., len(lst)-1; False otherwise.

    >>> is_ordering([0, 2, 1])
    True
    >>> is_ordering([0, 2, 1, 4])
    False
    >>> is_ordering([4, 3, 1, 2])
    False
    >>> is_ordering([3, 2, 0, 1])
    True
    """
    return sorted(lst) == list(range(len(lst)))
def contains_duplicates(seq):
    """Checks whether input sequence contains duplicate entries.

    Params : list, sequence of hashable elements
    Returns: True if some element appears at least twice in seq,
                False otherwise.

    >>> contains_duplicates('abc')
    False
    >>> contains_duplicates('aa')
    True
    >>> contains_duplicates([1, 2, 3])
    False
    >>> contains_duplicates([1, 1])
    True
    >>> contains_duplicates('')
    False
    """
    sorted_seeq = sorted(seq)
    for i in range(len(sorted_seeq) - 1):
        if sorted_seeq[i] == sorted_seeq[i + 1]:
            return True
    return False
def is_sorted(seq, order=None):
    """Checks whether input sequence is non-decreasing if traversed in given order.

    Params : 
        seq: sequence of comparable elements
        order: list of indices specifying the order in which to traverse seq
              If order is None, the natural order 0, 1, ..., len(seq)-1 is used
    Returns: True if seq[order[i]] <= seq[order[i+1]] for all
             i in range(len(seq)-1); False otherwise.
    For example:
    >>> is_sorted([1, 2, 10])
    True
    >>> is_sorted([10, 1, 5])
    False
    >>> is_sorted([10, 1, 5], [1, 2, 0])
    True
    """
    if order is None:
        order = list(range(len(seq)))
    for i in range(len(order) - 1):
        if seq[order[i]] > seq[order[i + 1]]:
            return False
    return True
# Task 4: Sort Keys
def sorted_by_sum(tab):
    """Sorts table according to sum of row entries.

    Parameter: table (tab) containing numbers
    Returns  : copy of tab with rows reordered such
               that sums of rows are non-decreasing

    For example:
    >>> table = [[1, 11], [5, 1], [2, 8]]
    >>> sorted_by_sum(table)
    [[5, 1], [2, 8], [1, 11]]
    """
    return sorted(tab, key=sum)
def longest_word(string):
    """Finds longest word in input string.

    For example:
    >>> longest_word('In the morning he liked to drink coffee')
    'morning'
    """
    words = string.split()
    return max(words, key=len)
def most_distinct_letters(word_seq):
    """Finds string in sequence with largest number of distinct characters.

    For example:
    >>> most_distinct_letters(['morning', 'afternoon', 'evening', 'night'])
    'afternoon'
    >>> most_distinct_letters(['seeview', 'waiter'])
    'waiter'
    """
    return max(word_seq, key=lambda word: len(set(word)))
def sorted_by_column(table, col):
    """Sorts table according to specified column.

    For example:
    >>> student_data = [
    ...    ('john', 'smith', 75),
    ...    ('jane', 'taylor', 45),
    ...    ('jane', 'singer', 80),
    ...    ('dave', 'miller', 90)]
    >>> sorted_by_column(student_data, 1)
    [('dave', 'miller', 90), ('jane', 'singer', 80), ('john', 'smith', 75), ('jane', 'taylor', 45)]
    >>> sorted_by_column(student_data, 2)
    [('jane', 'taylor', 45), ('john', 'smith', 75), ('jane', 'singer', 80), ('dave', 'miller', 90)]
    """
    return sorted(table, key=lambda row: row[col])
    

#### Task 4.2
def sorted_by_insert(lst, key=lambda x: x):
    result = lst[:]         
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        #  key(current)
        while j >= 0 and key(result[j]) > key(current):
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


# Task 5: Argsort

def argsort(lst):
    """Computes index ordering (permutation) corresponding to 
    non-decreasing sequence.

    Parameters  : lst - list of comparable elements
    Return      : list of indices representing the ordering of lst such that
                  lst[order[0]] <= lst[order[1]] <= ... <= lst[order[n-1]]

    Leaves the original list unchanged.

    >>> lst1 = [30, 2, 4, -1, 10]
    >>> argsort(lst1)
    [3, 1, 2, 4, 0]
    >>> lst1
    [30, 2, 4, -1, 10]
    >>> lst2 = [-1, -2, -3, -4]
    >>> argsort(lst2)
    [3, 2, 1, 0]
    """
    indices = list(range(len(lst)))
    n = len(indices)
    for i in range(1, n):
        key_index = indices[i]
        j = i - 1
        while j >= 0 and lst[indices[j]] > lst[key_index]:
            indices[j + 1] = indices[j]
            j -= 1
        indices[j + 1] = key_index
    return indices

def reordered(lst, order):
    """Produces a reordered copy of input list by applying permutation.

    Parameters: lst - list of elements to be reordered
                order - list of indices representing the desired ordering
    Returns   :  new list containing the elements of lst reordered according to order

    Causes no side-effects, in particular leaves lst unchanged.

    >>> reordered([4, 2, 3], [1, 2, 0])
    [2, 3, 4]
    >>> students = ['smith', 'taylor', 'singer', 'miller']
    >>> grades = [75, 45, 80, 90]
    >>> reordered(students, argsort(grades))
    ['taylor', 'smith', 'singer', 'miller']
    """
    return [lst[i] for i in order]


if __name__=='__main__':
    import doctest
    doctest.testmod(verbose=False)
