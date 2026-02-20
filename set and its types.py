Python 3.15.0a5 (v3.15.0a5:d51cc01c197, Jan 14 2026, 10:47:57) [Clang 17.0.0 (clang-1700.6.3.2)] on darwin
Enter "help" below or click "Help" above for more information.
#sets{}
a={3,5.6,"somu",5+9j,True,False,}
print(a)
{False, True, (5+9j), 3, 5.6, 'somu'}
type(a)
<class 'set'>
b={7,9,8,6,4,3,0}
print(b)
{0, 3, 4, 6, 7, 8, 9}
type(b)
<class 'set'>
#add
a={9,7,6,3,2,1,}
a.add(10)
a
{1, 2, 3, 6, 7, 9, 10}
#issubset()
b={8,7,6,5,3,2,1,4}
c={2,1,4}
c.issubset(b)
True
b.issubset(c)
False
d={2,3,4,5,6,7,8}
e={8,6,7,5}
e.issubset(d)
True
d.issubset(e)
False
#issuperset()
a={3,4,5,6,7,8,9}
b={4,5,6,7}
a.issuperset(b)
True
b.issuperset(a)
False
#union
a={3,4,5,6,7,8}
b={1,2,3,45,6,78,}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 45, 78}
#intersection()
a={1,2,3,4,5,6,7,8,9}
b={1,2,3,4,5,6,7,8,9}
a.intersection(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
c={5,6,7}
d={8,7,6,5}
c.intersection(d)
{5, 6, 7}
#difference()prints different values in assigned variable
a-{8,9,7,6,5}
{1, 2, 3, 4}
a={7,8,9,6,}
b={8,4,3,2}
a.difference(b)
{9, 6, 7}
b.difference(a)
{2, 3, 4}
#update
a={10,11,12,13,14,15}
b={10,11,12,13,14,15,16}
a.update(b)
a
{10, 11, 12, 13, 14, 15, 16}
b.update(a)
b
{10, 11, 12, 13, 14, 15, 16}
a.update(b)
a
{10, 11, 12, 13, 14, 15, 16}
#difference update()
a={2,3,4,5,6,7,8,9}
b={11,14,13,99}
a.difference_update(b)
a
{2, 3, 4, 5, 6, 7, 8, 9}
b.difference_update(a)

b
{99, 11, 13, 14}
a={2,3,4,5,6,7}
b={1,5,7,9,11,12}
a.difference_update()
a
{2, 3, 4, 5, 6, 7}
b.difference_update(a)
b
{1, 9, 11, 12}
#a.symmetric_difference
a={3,4,5,6,7,8,9}
b={1,2,3,8,9,10,11}
a.symmetric_difference(b)
{1, 2, 4, 5, 6, 7, 10, 11}
b.symmetric_difference(a)
{1, 2, 4, 5, 6, 7, 10, 11}
a
{3, 4, 5, 6, 7, 8, 9}
b
{1, 2, 3, 8, 9, 10, 11}
a,b
({3, 4, 5, 6, 7, 8, 9}, {1, 2, 3, 8, 9, 10, 11})
b,a
({1, 2, 3, 8, 9, 10, 11}, {3, 4, 5, 6, 7, 8, 9})
#symmetric_difference_update
a={1,3,5,7,9,11,13}
b={2,3,4,6,8,10,12}
a.symmetric_difference_update(b)
a
{1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
a
{1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
b
{2, 3, 4, 6, 8, 10, 12}
b.symmetric_difference_update(a)
b
{1, 3, 5, 7, 9, 11, 13}
#intersection_update()
a={7,8,9,10,11,12,13}
b={2,3,4,5,6,7,8,9}
a.intersection_update(b)
a
{8, 9, 7}
b.intersection_update(a)
b
{8, 9, 7}
#pop
a={5,6,7,8,9,}
a.pop
<built-in method pop of set object at 0x103bff840>
a.pop()
5
a.remove(9)
a
{6, 7, 8}
#copy
a={3,4,5,6,7,8,9}
a.copy()
{3, 4, 5, 6, 7, 8, 9}
#clear
a.clear()
a
set()
b=set()
b.add(60)
b
{60}
#discard
b.discard()
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    b.discard()
TypeError: set.discard() takes exactly one argument (0 given)
>>> b={9,8,7}
>>> b.discard()
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    b.discard()
TypeError: set.discard() takes exactly one argument (0 given)
>>> b.discard(7)
>>> b
{8, 9}
>>> #isdisjoint()
>>> a={2,3,4,5,6,7,89}
>>> b={2,3,45}
>>> a.isdisjoint(b)
False
>>> c={2,3,5}
>>> d={1,9,8}
>>> c.isdisjoint(d)
True
>>> #set has len but not count&index
>>> a={1,2,3,4,5}
>>> len(a)
5
>>> a.count(2)
Traceback (most recent call last):
  File "<pyshell#122>", line 1, in <module>
    a.count(2)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(4)
Traceback (most recent call last):
  File "<pyshell#123>", line 1, in <module>
    a.index(4)
AttributeError: 'set' object has no attribute 'index'
