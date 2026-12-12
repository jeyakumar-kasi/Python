




import heapq

a  = [45, 2, 6, 1, 4, 4, 9]
print("List: ", a)

results = heapq.nsmallest(4, a)
print("4 Minimum elements: ", results)

results = heapq.nlargest(3, a) 
print("3 Maximum elements: ", results)


heapq.heapify(a)
print("After sorting: ", a)

# Pop first item
first_item = heapq.heappop(a)
print("First Item Popped: ", first_item)
print("Now: ", a)



exit(0)



















# ------------------------------------------------------

from collections import deque

def search(lines, pattern, history=5):
    previous_lines = deque(maxlen=history)

    for idx, line in enumerate(lines, 1):
        print(idx, line)
        if pattern.lower() in line.lower():
            yield idx, (line, previous_lines)
        previous_lines.append((idx, line))


s = """
This is sample
text. It will
be used for several purposes in Python...
but it can be.
Anhthing you may lying in-between
should be moved out.
Not moved then it should be recorded.
Thank you.
"""
# print(s, end='===============\n\n')
f = s.split('\n')
history_count = 4
for idx, (line, previous_lines) in search(f, 'moved', history_count):
    print(f'Line No   History ({history_count})\n----------------------------')
    for line_no, pline in previous_lines:
        print(' ', line_no, ' \t ', pline, end='\n')
    print('\n', '\bLine No   Matched Line: \n', f' {idx} \t ', line, end='\n\n\n')



