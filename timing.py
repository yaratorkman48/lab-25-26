"""Template for the Python script to be implemented in the Week 6 lab
and as homework. Copy or rename this file to 'timing.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

Only start working on this file once you are done with lab6.py.
Also make sure that you have matplotlib installed. You can check this
by running 'pip3 list' from your operating systems command line or
in the terminal window of vscode.
"""

student_id1 = ""
student_id2 = ""

import os
from lab6 import print_table, without_iterated_outliers, mean, column_slice
from timeit import repeat
from matplotlib import pyplot as plt

### Functions for measurement

def argmin(lst):                             
    n = len(lst)                             
    min_val, min_ind = lst[0], 0             
    for i in range(1, n):                    
        if lst[i] < min_val:                 
            min_val, min_ind = lst[i], i    
    return min_ind                       

def selection_sort(lst):
    n = len(lst)
    for i in range(n):
        j = argmin(lst[i:]) + i
        lst[i], lst[j] = lst[j], lst[i]

def insert(k, lst):
    """
    accepts  : list lst of length n>k>=0 of comp. elements
               such that lst[:k] is sorted
    post-cond: lst[:k+1] is sorted
    """
    j = k
    while j > 0 and lst[j - 1] > lst[j]:
        lst[j - 1], lst[j] = lst[j], lst[j - 1]
        j = j - 1

def insertion_sort(lst):
    """
    accepts  : list lst of length n of comp. elements
    post-cond: lst has same elements as on call but
               for all i in range(1,n), lst[i-1]<=lst[i]
    """
    for i in range(1, len(lst)):
        insert(i, lst)

def repeat_across_input_sizes(stmt, ns, number=1, reps=1000):
    """Repeatedly measures execution time of statement accross a range of input sizes.

    Params : stmt, string of Python statement to be timed
             ns, sequence of input sizes for which stmt shall be timed
             number, number of times the statement is run
             reps, number of times the timing is repeated
    Returns: table of m times reps floats where m is the number of input sizes
             containing in each row the reps timing results

    For each timing experiment the following Python variables are provided for testing purposes:
    - n, the input size
    - r, a random integer between 0 and n-1 (included)
    - lst1, a list with numbers 0 to n-1 (increasing order)
    - lst2, a list with numbers -1 to -n (decreasing order)
    - set1, a set with numbers 0 to n-1

    Statements can refer to these variable names.
    For example: n-1 in lst1
    """
    times = []
    for n in ns:
        setup = f'from random import randint; n={n}; \
            lst1=list(range({n})); lst2=list(range(-1, {-n}-1, -1)); set1=set(range({n})); r=randint(0, {n}-1)'
        times.append(repeat(stmt, setup=setup, number=number, globals=globals(), repeat=reps))
    return times

### Functions for Task 3
def aggregate_rows(times):
    """
    Aggregates a table of timing measurements by cleaning outliers
    and calculating the mean for each row.
    
    Params : times, a list of lists (table) where each row represents measurements for a specific input size.
    Returns: a list of floats, where each float is the clean mean of a row.
    For Example:
    >>> times = repeat_across_input_sizes('len(lst1)', [10, 20, 30, 40, 50], reps=8)
    >>> mean(times[1])
    7.799826562404633e-08
    >>> times_with_outliers = [row + [10**-4] for row in times]
    >>> aggregate_rows(times_with_outliers)
    [7.799826562404633e-08, 1.5799650194809332e-07, 2.3699479293824e-07, 3.1599308392838664e-07, 3.949913749185333e-07] 
    """
    aggregated_results = []
    for row in times:
        clean_row = without_iterated_outliers(row)
        row_mean = mean(clean_row)
        aggregated_results.append(row_mean)
    return aggregated_results

def measure_group(stmts, ns, reps):
    """
    Measures execution time for a group of statements.
    Returns a table (list of lists) ready for print_table.
    Params : stmts, list of strings where each string is a Python statement to be timed
             ns, sequence of input sizes for which statements shall be timed
             reps, number of times the timing is repeated
    Returns: table of len(stmts) rows and len(ns) columns where each row
             contains the average execution times for the corresponding statement
             across the different input sizes.
    For Example:
    >>> stmts = ['len(lst1)', 'lst1[0]', 'lst1[0]=-1']
    >>> ns = [10, 20, 30]
    >>> reps = 5
    >>> table_data = measure_group(stmts, ns, reps)
    >>> len(table_data)
    3
    >>> len(table_data[0])
    3
    """
    table_data = []
    for stmt in stmts:
        raw_times = repeat_across_input_sizes(stmt, ns, number=1, reps=reps)
        avg_times = aggregate_rows(raw_times)
        table_data.append(avg_times)
    return table_data                
### Functions for Task 4: Plotting
def plot_graph(title, stmts, ns, table_data):
    """
    Plots the timing data and saves to file.
    """
    plt.figure() # פתיחת דף חדש
    for i in range(len(stmts)):
        stmt_name = stmts[i]
        times = table_data[i]
        plt.plot(ns, times, label=stmt_name)

    plt.xlabel('n (Input Size)')
    plt.ylabel('Time (seconds)')
    plt.title(title)
    plt.legend()
    plt.grid(True)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. יוצרים נתיב מלא לתמונה
    filename = os.path.join(script_dir, f"{title}.png")
    
    plt.savefig(filename)     
    print(f"Graph saved: {filename}") # תראי בטרמינל את הנתיב המלא!
    plt.close()
    filename = f"{title}.png"
    plt.savefig(filename)     # שומר את התמונה
    print(f"Graph saved: {filename}")
    plt.close()               # סוגר את הגרף בזיכרון


if __name__ == '__main__':
    basic_statements = ['len(lst1)', 'lst1[0]', 'lst1[0]=-1']
    creation_statements = ['list(range(n))', 'set(range(n))', 'range(n)']
    containment_statements = ['0 in lst1', 'n-1 in lst1', '0 in set1', 'n-1 in set1']
    deletion_statements = ['lst1.pop(0)', 'lst1.pop(-1)', 'set1.remove(0)', 'set1.remove(n-1)']
    addition_statements = ['lst1.append(n)', 'lst1.insert(0, -1)', 'set1.add(-1)', 'set1.add(n)']
    sorting_statements = ['lst1.sort()', 'lst2.sort()', 'selection_sort(lst1)', 'selection_sort(lst2)', 'insertion_sort(lst1)', 'insertion_sort(lst2)']
    with open('timing.txt', 'w') as out_file:
        ns_regular = list(range(100, 1001, 100))
        ns_sorting = list(range(10, 51, 10)) 
        tasks = [
            ("Basic", basic_statements, ns_regular, 1000),
            ("Creation", creation_statements, ns_regular, 1000),
            ("Containment", containment_statements, ns_regular, 1000),
            ("Deletion", deletion_statements, ns_regular, 1000),
            ("Addition", addition_statements, ns_regular, 1000),
            ("Sorting", sorting_statements, ns_sorting, 100)]
        for title, stmts, ns, reps in tasks:
            print(f"Processing {title}...") 
            data = measure_group(stmts, ns, reps)
            col_ids = [str(n) for n in ns]
            print(f"\n--- {title} ---", file=out_file)
            print_table(data, row_ids=stmts, col_ids=col_ids, file=out_file)
            print(f"\n--- {title} ---")
            partial_data = column_slice(data, step=2) 
            partial_cols = column_slice([col_ids], step=2)[0]
            print_table(partial_data, row_ids=stmts, col_ids=partial_cols)
            plot_graph(title, stmts, ns, data)
