"""Template for the main Python module to be implemented in the Week 6 lab
and as homework. Copy or rename this file to 'lab6.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

Once you finished the functions in this module, continue your work in the
script based on the other template 'timing_template.py' into which
some of the functions of this module 'lab6' are imported.
"""

student_id1 = ""
student_id2 = ""

# Task 1: Statistics

def mean(nums):
    """Computes the mean of a collection of numbers.

    Params : nums, non-empty collection of numbers
    Returns: the mean value of the numbers in nums

    For example:
    >>> mean([1, 2, 3])
    2.0
    >>> mean({-1, 11})
    5.0
    """
    s =0
    for i in nums:
        s += i
    return s/len(nums)

def variance(nums):
    """Computes the variance of a collection of numbers.

    Params : nums, non-empty collection of numbers
    Returns: the variance of the numbers in nums,
             i.e., ((x1-m)^2 + (x2-m)^2 + ... + (xn-m)^2)/n
             where m is the mean value of nums and
             x1, ..., xn are the elements of nums
    
    For example:
    >>> variance([-1, 1])
    1.0
    >>> variance([0, 0, 0, 0, 0, 0, 0, 0, 10, -10])
    20.0
    >>> from math import isclose
    >>> isclose(variance({0, 1, 2}), 2/3)
    True
    """
    m =mean(nums)
    mone =0 
    for i in nums:
        mone += (i - m)**2
    return mone/len(nums)

def without_outliers(nums):
    """Removes outliers from collection of numbers.
    
    Params : nums, non-empty collection of numbers
    Returns: list with all numbers x in nums such that
             the absolute difference between x and
             the mean value of nums does not
             exceed two standard deviations of nums
             (square-root of the variance)

    For example:
    >>> without_outliers([0, 0, 0, 0, 0, 0, 0, 0, 10, -10])
    [0, 0, 0, 0, 0, 0, 0, 0]
    >>> without_outliers([0, 0, 0, 0, 0, 0, 0, 0, 10, -10, 100, -100])
    [0, 0, 0, 0, 0, 0, 0, 0, 10, -10]
    """
    res =[]
    sd = variance(nums)**0.5
    m = mean(nums)
    for x in nums:
        if abs(x - m) <= 2*sd:
            res.append(x)
    return res

def without_iterated_outliers(nums):
    """Repeadedly removes outliers from collection until
    no further outliers detected.

    Params : nums, non-empty collection of numbers
    Returns: res = without_outliers(without_outliers(...(without_outliers(coll))))
             such that without_outliers(res) is equal to res, i.e.,
             no further outliers are found

    >>> without_iterated_outliers([0, 0, 0, 0, 0, 0, 0, 0, 10, -10, 100, -100])
    [0, 0, 0, 0, 0, 0, 0, 0]
    """
    while True:
        res = without_outliers(nums)
        if len(res) == len(nums):
            break
        nums = res
    return res

## Task 2: Table Presentation

def column_slice(data, start=0, stop=None, step=1):
    """Selects a slice of a table with respect to the columns.
    
    Params : data, m by n table of arbitrary elements
             start, int determining the start of slice (inclusive)
             stop, int determining the stop of slice (exclusive)
             step, int determining the step length of the slice

    For example:
    >>> table = [[1, 2, 3, 4], [5, 6, 7, 8]]
    >>> column_slice(table, 2)
    [[3, 4], [7, 8]]
    >>> column_slice(table, stop=2)
    [[1, 2], [5, 6]]
    >>> column_slice(table, step=2)
    [[1, 3], [5, 7]]
    """
    new_table = []
    for row in data:
        new_row = row[start:stop:step]
        new_table.append(new_row)
    return new_table

def formatted_string(val, min_width):
    """Converts value to string with minimal length aligning
    non-number values left and numbers right.
    
    Params : val, any Python value
             min_width, integer greater than 6
    Returns: string that represents values where
             - floats are converted to scientitic notation exploiting
               the whole available width for precision while leaving
               space for the decimal point, a potential sign symbol,
               and a two-digit exponent
             - ints are right-aligned
             - all other values are simply converted to their
               standard string represention and left-aligned
               
    For example:
    >>> formatted_string(0.00011, 10)
    ' 1.100e-04'
    >>> formatted_string(0.000112233, 10)
    ' 1.122e-04'
    >>> formatted_string(-0.00011, 10)
    '-1.100e-04'
    >>> formatted_string(10, 4)
    '  10'
    >>> formatted_string(327, 4)
    ' 327'
    >>> formatted_string('title', 12)
    'title       '
    """
    if isinstance(val, float):
        precision = min_width - 7 # space for decimal point, sign, exponent
        return f"{val:{min_width}.{precision}e}"
    elif isinstance(val, int):
        return f"{val:>{min_width}}"
    else:
        return f"{str(val):<{min_width}}"

import sys

def print_table(data, row_ids=None, col_ids=None, cell_width=9, cel_sep=' ', id_data_sep = ' | ', file=None):
    """ Prints a table in well-readable form.

    Params     : data, non-empty regular sequence of sequences of values
                 row_ids, sequence of strings representing row names
                    or None (default)
                 col_ids, sequence of strings representing column names
                    or None (default)
                 cell_width, int representing fixed width of data columns
                    (default 9) that is large enough to fit all data values
                 file, TextIO that determines file to be written to
                    or None (default)
    Returns    : nothing (None)
    Side-effect: prints table to specified file
                 (if None prints to sys.stdout)

    Cells in data columns are formatted like specified in formated_string
    with the specified width.

    Row ids in the first column are formatted with the minimal width sufficient to
    hold the longest row id.

    Default behaviour:
    - If no row ids are supplied, function uses 1, 2, ...
    - If no column ids are supplied, function uses A, B, C (assumes less than 27 columns)
    - If no file is provided, function writes to sys.stdout (usually the screen)

    For example:
    >>> table = [
    ... ['abc', 0.1, 1],
    ... ['defg', 0.001, 2],
    ... ['h', -100.666666, 5000]
    ... ]
    >>> print_table(table)
      | A         B         C        
    ---------------------------------
    1 | abc        1.00e-01         1
    2 | defg       1.00e-03         2
    3 | h         -1.01e+02      5000
    >>> row_ids = ['Israel', 'Germany', 'Russia']
    >>> col_ids = ['Pop.', 'Area', 'GDP']
    >>> data = [
    ... [10147200, 22072, 567550000000.0],
    ... [83491249, 357114, 6154000000000.0],
    ... [143569049, 17098246, 2541000000000.0]
    ... ]
    >>> file = open('test.txt', 'w')
    >>> print_table(data, row_ids, col_ids, cell_width=10, file=file)
    >>> file.close()
    >>> file = open('test.txt', 'r')
    >>> print(file.read())
            | Pop.       Area       GDP       
    ------------------------------------------
    Israel  |   10147200      22072  5.676e+11
    Germany |   83491249     357114  6.154e+12
    Russia  |  143569049   17098246  2.541e+12
    <BLANKLINE>
    >>> file.close()
    """
    if file is None:
        file = sys.stdout
    if row_ids is None:
        row_ids = [str(i+1) for i in range(len(data))]
    if col_ids is None:
        col_ids = [chr(ord('A') + i) for i in range(len(data[0]))]
    max_row_id_length = max(len(rid) for rid in row_ids)
    header_str = ' ' * (max_row_id_length) + id_data_sep
    header_str += cel_sep.join(formatted_string(cid, cell_width) for cid in col_ids)
    print(header_str, file=file)
    print('-' * len(header_str), file=file)
    for rid, row in zip(row_ids, data):
        row_str = f"{rid:<{max_row_id_length}}" + id_data_sep
        row_str += cel_sep.join(formatted_string(val, cell_width) for val in row)
        print(row_str, file=file)
if __name__=='__main__':
    import doctest
    doctest.testmod()