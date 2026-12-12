a = [4, 3, 1, "YES", 10, 9, 1, "Z", 8]

def swap(x, y):
    t = a[y]
    a[y] = a[x]
    a[x] = t
 
def s(reverse=False):
    for i in range(1, len(a)):
        for j in range(i):
            if isinstance(a[j], str) \
            or reverse \
            or (not isinstance(a[i], str) 
                and (a[j] < a[i] if reverse else a[j] > a[i])
            ):
                swap(i, j)

print(a)
s()
print("In Order: ", a)
s(True)
print("In reverse Order: ", a)



# [4, 3, 1, 'YES', 10, 9, 1, 'Z', 8]
# In Order:  [1, 1, 3, 4, 8, 9, 10, 'Z', 'YES']
# In reverse Order:  ['YES', 'Z', 10, 9, 8, 4, 3, 1, 1]

# === Code Execution Successful ===