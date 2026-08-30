# lab-25-26
Python for Information system 
Lab work for the Python for Information Systems course (2025–26), B.Sc. in Information Systems, University of Haifa.

Each file is a standalone module of functions written to a given specification, with the docstring stating the parameters, the return value, worked examples as doctests, and — where the task asked for it — the algorithm's recurrence relation and computational complexity.

Labs were done in a pair, as required by the course.

Contents
File	Topic	Selected functions
lab5.py	Sorting, search keys, argsort	argmin, selection_sort, median, is_permutation, is_sorted, sorted_by_column, argsort, reordered
lab7.py	Iterative problem reduction (while loops)	num_decimal_digits, power_basic / power_advanced, is_prime, prime_factorisation, root (bisection), two_sum_unsorted / two_sum_sorted
lab8.py	Recursion and divide & conquer	gcd, binary_search, summation, palindrome, disjoint, majority_element, max_sum_prefix_linear
lab9.py	Debugging, decomposition, complexity	max_sum_prefix, second_largest, consecutive_free_seats, is_strong_password, longest_increasing_subseq, minsum_start
Themes covered
Algorithm design patterns — problem reduction with loops, recursion, divide and conquer, and the sliding-window technique.
Complexity analysis — most functions come in two versions, a straightforward one and an efficient one, so the difference can be measured and argued: power_basic O(n) vs power_advanced O(log n); two_sum_unsorted O(n²) vs two_sum_sorted O(n log n); max_sum_prefix O(n²) vs max_sum_prefix_linear O(n); minsum_start_inefficient O(k(n−k)) vs minsum_start O(n−k).
Specification and testing — every function documents its contract and is verified by doctests.
Debugging — lab9.py keeps the buggy version of a function next to the corrected one (*_buggy), with a comment explaining what the fault was (off-by-one bounds, a recursion that fails to shrink the interval, an approach that breaks on unordered or duplicate input).
Decomposition — lab9.py also contrasts monolithic implementations (*_monolithic) with the same logic split into small, reusable, separately testable functions.
Running the code

Python 3.10+, no external dependencies.

bash
python lab5.py     # runs the doctests in that module
python -m doctest lab8.py -v

Each module runs its own doctests when executed directly:

python
if __name__ == '__main__':
    import doctest
    doctest.testmod()
Notes
Coursework submitted for assessment; kept here as a record of the semester's work.
Where a lab asked for a specific technique (recursion only, no built-ins beyond len; a while loop rather than for), the implementation follows that constraint even when a shorter Python idiom exists.
