#!/usr/bin/env python3



s = "the string"

print("the reverse is:", s[::-1])

#check if a number is prime


def prime_number(number):
	
	if number < 2:
		return False
		"""
	first_hundred_diviseur = [x for x in range(1,10001) if x % 2]
	if number in first_hundred_diviseur:
		return False
	for elt in first_hundred_diviseur:
		if number % elt:
			return False
	"""
	for x in range(2,int(number**(1/2))+1):
		if number % x:
			return False
	return True
	
print(prime_number(12))


def fibonacci(n):
	a, b = 0,1
	for _ in range(n):
		a,b = b, a + b
	return a


print(fibonacci(6))

######

def sum_digit(number):
	string = str(number)
	digits = [ int(digit) for digit in string]
	return sum(digits)
	
#number = int(input("number: "))
#print(sum_digit(number))
	
	
def palindrome(number):
	string = str(number)
	reverse = string[::-1]
	if string == reverse:
		return True
	return False
	
number = int(input("number: "))
print(palindrome(number))
		

