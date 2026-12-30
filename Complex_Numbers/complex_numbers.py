import math
class Complex():

    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary



    def __add__(self, no):
        real_result = self.real + no.real
        imaginary_result = self.imaginary + no.imaginary

        return Complex(real_result, imaginary_result)


    def __sub__(self, no):
        real_result = self.real - no.real
        imaginary_result = self.imaginary - no.imaginary

        return Complex(real_result, imaginary_result)


    def __mul__(self, no):
        real_result = (self.real * no.real) - (self.imaginary * no.imaginary)
        imaginary_result = (self.real * no.imaginary) + (self.imaginary * no.real)

        return Complex(real_result, imaginary_result)


    def __truediv__(self, no):
        Denominator = (no.real * no.real) + (no.imaginary * no.imaginary)

        real_result = ((self.real * no.real) + (self.imaginary * no.imaginary)) /Denominator
        imaginary_result = ((self.imaginary* no.real) - (self.real * no.imaginary)) /Denominator

        return Complex(real_result, imaginary_result)


    def mod(self):
        real_result = math.sqrt((self.real * self.real) + (self.imaginary * self.imaginary))

        return Complex(real_result, 0)




    def __str__(self):
        if self.imaginary == 0:
            result = f"{self.real:.2f}+0.00i"

        elif self.real == 0:

            if self.imaginary >= 0:
                result = f"0.00+{self.imaginary:.2f}i"

            else:
                result = f"0.00-{abs(self.imaginary):.2f}i"

        elif self.imaginary > 0:
            result = f"{self.real:.2f}+{self.imaginary:.2f}i"

        else:
            result = f"{self.real:.2f}-{abs(self.imaginary):.2f}i"


        return result






if __name__ == '__main__':
    c = map(float, input().split())
    d = map(float, input().split())

    x = Complex(*c)
    y = Complex(*d)

    print(*map(str, [x+y, x-y, x*y, x/y, x.mod(), y.mod()]), sep="\n")
