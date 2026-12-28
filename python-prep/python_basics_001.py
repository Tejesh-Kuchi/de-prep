1.#Check whether a number is even or odd
#is_even(n)

def is_even(input_number):
    if input_number%2 == 0:
        return True
    else:
        return False

assert is_even(5) == False
assert is_even(4) == True
assert is_even(0) == True

a = is_even(-8)

print(a)


#2.Find the largest of three numbers without max()

def largest_of_three(a, b, c):
    if a>=b and a>=c:
        return a 
    elif b>=a and b>=c:
        return b
    else:
        return c

assert largest_of_three(1,2,3) == 3
assert largest_of_three(5,2,3) == 5
assert largest_of_three(1,2,7) == 7
assert largest_of_three(-2,-2,2) == 2

print(largest_of_three(5,5,1))


#3.Calculate electricity bill using different consumption slabs
#electricity_bill(units)

def electricity_bill(units):
    if units <0: 
        return 0
    elif units<=100:
        return units*3
    else:
        return ((units-100)*5)+(100*3)


assert electricity_bill(0)==0
assert electricity_bill(100)==300
assert electricity_bill(150)==550
assert electricity_bill(200)==800
assert electricity_bill(-100)==0

print("All test cases passed!")
print(electricity_bill(150))

