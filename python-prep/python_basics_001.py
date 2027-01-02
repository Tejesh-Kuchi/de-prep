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

#4.Calculate income tax using progressive slabs
#income_tax(income)

def income_tax(income):
    if income < 0:
        #raise ValueError("Income cannot be negative")
        return 0

    if income <= 300000:
        return 0.0

    elif income <= 700000:
        return (income - 300000) * 0.05

    elif income <= 1200000:
        return (400000 * 0.05) + ((income - 700000) * 0.20)

    else:
        return (400000 * 0.05) + (500000 * 0.20) + ((income - 1200000) * 0.30)

assert income_tax(50000.0) == 0.0
assert income_tax(500000.0) == 10000.0
assert income_tax(550000.50) == 12500.025000000001
assert income_tax(0.0) == 0
assert income_tax(-50000.0) == 0
assert income_tax(1100000.0) == 100000.0
assert income_tax(1500000.0) == 210000.0
print("All tests passed!")

print(income_tax(550000.50))


#5.Validate username and password against given rules
#is_valid_login(username, password)
import string
def is_valid_login(username,password):
    if username is not "" and len(password)>=8 and any(char.isdigit() for char in password) and any(char in string.punctuation for char in password) and any(char.isupper() for char in password):
        return True
    else:
        return False

assert is_valid_login("","fgsdfusd34e34") == False
assert is_valid_login("Tej","tejesh567") == False
assert is_valid_login("","") == False
assert is_valid_login("tej","tej") == False
assert is_valid_login("tej","Tej@#_2019tj") == True
assert is_valid_login("tej","tej@#_2019tj") == False

print(is_valid_login("teju","tej2001tj"))

#6 Check whether a number is prime
#is_prime(n)

def is_prime(n):
    if n<=0 or n==1:
        return False
    
    if n==2:
        return True
    
    for i in range(2,(int((n*0.5)+1))):
        if n%i ==0:
            return False

    return True

assert is_prime(1) == False
assert is_prime(2) == True
assert is_prime(11) == True
assert is_prime(12) == False

print(is_prime(1))


#7 Calculate the sum of numbers from 1 to N
#sum_to_n(n)
def sum_to_n(n):
  
    if n <=0:
        return 0

    total = 0

    for i in range(1,n+1):
        total +=i
    return total

assert sum_to_n(0)==0
assert sum_to_n(5)==15

print(sum_to_n(10))

#8 Count the digits in a number
# count_digits(n)

def count_digits(n):
    n = abs(n)
    if n == 0:
        return 1

    digit = 0

    while n != 0:
        n = n // 10
        digit += 1

    return digit


assert count_digits(10) == 2
assert count_digits(0) == 1
assert count_digits(5555) == 4
assert count_digits(556) == 3

print(count_digits(-556))


#9 Calculate the sum of digits
#sum_of_digits(n)


def sum_of_digits(n):
    n=abs(n)
    total=0

    while n!=0:
        total+=n%10
        n=n//10
    return total    

assert sum_of_digits(1234)==10
assert sum_of_digits(123)==6
assert sum_of_digits(0)==0


print(sum_of_digits(-12345))


#10 Reverse a number without converting it into a string.
#rev_of_digits(n)


def rev_of_digits(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    total=0

    while n!=0:

        total = total*10+n%10
        n=n//10
    return total*sign    

assert rev_of_digits(1234)==4321
assert rev_of_digits(123)==321
assert rev_of_digits(0)==0


print(rev_of_digits(-12345))



#11 Generate the Fibonacci sequence
#fibonacci(n)

def fibonacci(n):
    a=0
    b=1
    for i in range(n):
        a,b=b,a+b
    return a

assert fibonacci(2)==1
assert fibonacci(4)==3

print(fibonacci(6))

#12.Find the GCD of two numbers
#gcd(a, b)

def gcd(a, b):

    a = abs(a)
    b = abs(b)

    if a == 0:
        return b


    for i in range(min(a, b), 0, -1):

        if a % i == 0 and b % i == 0:
            return i

    return 0

assert gcd(12, 18) == 6
assert gcd(20, 30) == 10
assert gcd(7, 13) == 1
assert gcd(100, 25) == 25
assert gcd(0, 10) == 10

print("All tests passed!")
print(gcd(2,20))

#13. Find the largest element in a list without max()
#largest(nums)

def largest(nums):

    if not nums:
        return None

    largest_num = nums[0]

    for num in nums:
        if num > largest_num:
            largest_num = num

    return largest_num

#14.Find the second largest element in a list

def second_largest(nums):

    if len(nums) < 2:
        return None

    largest_num = float('-inf')
    second_largest = float('-inf')

    for num in nums:

        if num > largest_num:
            second_largest = largest_num
            largest_num = num

        elif num > second_largest and num != largest_num:
            second_largest = num

    if second_largest == float('-inf'):
        return None

    return second_largest

print("All tests passed!")
print(second_largest([2, 3, 5, 6]))

#15 Calculate the sum of all list elements
# total(nums)

def total(nums):
    if not nums:
        return None

    total = 0
    for num in nums:
        total+=num
    return total

assert total([2,3,4]) == 9
assert total([]) == None
assert total([-2,-3,-4]) == -9
assert total([5,-5,5]) == 5

print(total([]))

#16 Separate even and odd numbers into two lists
# split_even_odd(nums)
def split_even_odd(nums):
    even = []
    odd = []
    for num in nums:
        if num%2==0:
            even.append(num)
        else:
            odd.append(num)
    return even,odd


assert split_even_odd([2,3,4,6]) == ([2,4,6],[3])
assert split_even_odd([7,8,4,6]) == ([8,4,6],[7])
assert split_even_odd([9,0,5,6]) == ([0,6],[9,5])
print(split_even_odd([2,3,-3,5,7]))



#17 Reverse a list without reverse() or slicing
# reverse_list(nums)
def reverse_list(nums):
    if not nums:
        return None
    reverse_list = []

    for i in range(len(nums)-1,-1,-1):
        reverse_list.append(nums[i])
    return reverse_list

assert reverse_list([1,5,6,5]) == [5,6,5,1]
assert reverse_list([1,3,6,5]) == [5,6,3,1]
assert reverse_list([]) == None

print(reverse_list([5,1,5,6]))

#18 Find the second-largest distinct element
#second_largest(nums)

def second_larg(nums):
    if  len(nums) <2:
        return None
    
    largest_num = float('-inf')
    second_num = float('-inf')

    for num in nums:
        if num>largest_num:
            second_num=largest_num
            largest_num = num
        elif num>second_num and num!=largest_num:
            second_num=num
    return second_num

assert second_larg([4,1,4]) == 1
assert second_larg([]) == None
assert second_larg([8,6,5,4]) == 6

print(second_larg([8,4,6,9]))

#19 Rotate a list to the right by K positions
# rotate_right(nums, k)

def rotate_right(nums,k):
    if not nums:
        return None

    k = k%len(nums)

    for i in range(k):
        last = nums.pop()
        nums.insert(0,last)
    return nums

assert rotate_right([],0)==None
assert rotate_right([2,5,6,3],1)==[3,2,5,6]
assert rotate_right([2,5,6,3],2)==[6,3,2,5]

print(rotate_right([1,2,6,8],2))


#20 Remove duplicate elements while preserving order
# remove_duplicates(items)

def remove_duplicates(items):
    if not items:
        return []
    result  = []
    for  item in items:
        if item not in result:
            result.append(item)
    return result

assert remove_duplicates([]) == []
assert remove_duplicates([2,3,2,4]) == [2,3,4]
assert remove_duplicates([-2,0,-2,3]) == [-2,0,3]

print(remove_duplicates([5,5,4,4,6,78,78,9,0]))

#21 Find common elements between two lists
#  common_items(a, b)

def common_items(a,b):
    if not a or not b:
        return []
    result = []
    for item in a:
        if item in b and item not in result:
            result.append(item)
    return result

print(common_items([1,2,3],[1,2,3,4]))


assert common_items([],[]) == []
assert common_items([1,2,3],[3]) == [3] 
assert common_items([4,4,4,4],[]) == []

#22 Find elements present in one list but not another
# only_in_first(a, b)

def only_in_first(a, b):
    if not a:
        return []

    result_a = []

    for item in a:
        if item not in b and item not in result_a:
            result_a.append(item)

    return result_a


assert only_in_first([1, 2, 3], [1, 2]) == [3]
assert only_in_first([1, 2, 3], []) == [1, 2, 3]
assert only_in_first([], [1, 2]) == []
assert only_in_first([1, 1, 2, 3], [2]) == [1, 3]

def symmetric_differences(a, b):


    result_a = []


    for item in a:
            if item not in b and item not in result_a:
                result_a.append(item)
    

    for item in b:
        if item not in a and item not in result_a:
            result_a.append(item)

    return result_a

print(symmetric_differences([1,2,3,4],[1,2,3,5]))
assert symmetric_differences([1, 2, 3, 4], [1, 2, 3, 5]) == [4, 5]
assert symmetric_differences([1, 2], [3, 4]) == [1, 2, 3, 4]
assert symmetric_differences([1, 2], [1, 2]) == []
assert symmetric_differences([], [1, 2]) == [1, 2]
assert symmetric_differences([1, 1, 2], [2, 3, 3]) == [1, 3]
assert symmetric_differences([1, 2, 3], []) == [1, 2, 3]


#using set
def symmetric_set(a,b):
    return list((set(a)) - (set(b)))
print(symmetric_set([1,2,3,4,8],[1,2,3,4,5,6,7]))

#23 Find missing numbers from a sequence
# missing_numbers(nums)
def missing_numbers(nums):
    if not nums:
        return []

    result = []

    smallest = min(nums)
    largest = max(nums)

    for num in range(smallest, largest + 1):
        if num not in nums:
            result.append(num)
    return result

assert missing_numbers([1, 2, 5]) == [3, 4]; assert missing_numbers([1, 2, 3]) == []

print(missing_numbers([1,3,4,5,6,7]))

