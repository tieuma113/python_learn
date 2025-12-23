def foo(lst):
    lst.append(1)

def bar(lst):
    lst = lst + [2]

a = []
foo(a)
bar(a)
print(a)