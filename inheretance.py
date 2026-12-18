class A:
    vara=10
    
class B:
    varb=12
    
class C(A,B):
    varc=15

c1=C
print(c1.vara)
