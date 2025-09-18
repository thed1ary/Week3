class A:
    def hello(self):
        print("Hello from A")

class B(A):
    # B, A
    def hello(self):
        print("Hello from B")
        super().hello()

class C(A):
    # C, A
    def hello(self):
        print("Hello from C")
        super().hello()

class D(B, C):
    def hello(self):
        print("Hello from D")
        super().hello()

# task1.
class E(C):
    # E, C
    pass

class F(B, E):
    # F, B, E
    pass

# task3.
# class G(E, B):
#     pass
# class H(F, G):
#     pass

# task2.
print(F.mro())
