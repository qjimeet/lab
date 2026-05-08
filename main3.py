# Required Packages: None (Standard Python Library only)

"""
# Hadoop Word Count Program
# Note: Hadoop programs are traditionally written in Java. However, Python IS usable 
# for writing Hadoop MapReduce programs by using Hadoop Streaming. Hadoop Streaming 
# allows you to create and run MapReduce jobs with any executable or script as the mapper 
# and/or the reducer. Python scripts read from standard input (sys.stdin) and write to 
# standard output (sys.stdout).
# 
# Below is a Python implementation of both the Mapper and Reducer for Hadoop Streaming.
"""

import sys

def mapper():
    """
    Mapper: Reads lines from standard input, splits them into words, 
    and emits a key-value pair for each word (word, 1).
    """
    for line in sys.stdin:
        # Remove leading and trailing whitespace
        line = line.strip()
        # Split the line into words
        words = line.split()
        # Output tuples (word, 1) in tab-delimited format
        for word in words:
            print(f"{word}\t1")

def reducer():
    """
    Reducer: Reads sorted key-value pairs from standard input, aggregates 
    the counts for each word, and outputs the final count.
    """
    current_word = None
    current_count = 0
    word = None

    # Input comes from STDIN, which is sorted by the mapper output keys (words)
    for line in sys.stdin:
        # Remove leading and trailing whitespace
        line = line.strip()

        # Parse the input we got from mapper.py
        try:
            word, count = line.split('\t', 1)
            count = int(count)
        except ValueError:
            # If the line was not formatted correctly, skip it
            continue

        # Since Hadoop sorts the mapper output by key before passing it to the reducer,
        # all identical words will be grouped together.
        if current_word == word:
            current_count += count
        else:
            if current_word:
                # Output the accumulated count for the previous word
                print(f"{current_word}\t{current_count}")
            current_word = word
            current_count = count

    # Output the last word if needed
    if current_word == word:
        print(f"{current_word}\t{current_count}")

if __name__ == "__main__":
    # In a real Hadoop Streaming execution, you would separate the mapper and reducer 
    # into two files (e.g., mapper.py and reducer.py).
    # Here, we provide a simple argument switch to demonstrate functionality locally.
    
    if len(sys.argv) > 1 and sys.argv[1] == "mapper":
        mapper()
    elif len(sys.argv) > 1 and sys.argv[1] == "reducer":
        reducer()
    else:
        print("Usage: python main3.py [mapper|reducer]")
        print("Note: Provide text via standard input. Example: echo 'hello world hello' | python main3.py mapper")
