a = 10
b = 6
def bits(m,width=4):
    return format(m&((1<<width)-1),f'0{width}b')
print(bits(a))
print("The value is :",a&b)
print(bits(a&b))
print("The value of'OR'is : ",a|b)
print(bits(a|b))
print("The value of'XOR'is : ",a^b)
print(bits(a^b))
print("The value of'NOT'is : ",~a)
print(bits(a))
print(bits(~a))