Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#Arthimatic operator
a=3
b=6
print(a+b)
9
print(a-b)
-3
print(a*b)
18
print(a//b)
0
print(a/b)
0.5
print(a**b)
729
print(a*b)
18
print(a%b)
3
#assignment operator
a=4
b=8
a+=b
a
12
a-=2
a
10
a*=5
a
50
a//=3
a
16
a/=5
a
3.2
a*=4
a
12.8
a%=3
a
0.8000000000000007
b+=a
b
8.8
b-=4
b
4.800000000000001
b*=2
b
9.600000000000001
b//=3
b
3.0
b/=2
b
1.5
b%=3
b
1.5
b**=2
b
2.25
#comparision operator
a=4
b=8
a<b
True
a>b
False
b<a
False
b>a
True
a<=b
True
a>=b
False
a!=b
True
a==b
False
#logical operator
a=3
b=6
a<b and b>a
True
a<=b and b>=a
True
a!=b and b==a
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or b==a
True
not true
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> not True
False
>>> not False
True
>>> #identify operator
>>> a=6
>>> if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> if type(a) is not int:
...     print("is not int")
... 
...     
>>> 
>>> #membership operator
...     
>>> a=7,4,8,12,22,5,4
>>> if 5 in a:
... 
... 
...     print(5)
... 
...     
5
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> b="akshi","course","python"
>>> if "python" in a:
...     print("true")
... 
...     
>>> 
>>> 
>>> if "python" in b:
...     print("true")
... 
...     
true
