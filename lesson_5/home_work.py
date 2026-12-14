#Task 1
def doubling_numbers(numbers):
    for number in numbers:
        print(number ** 2)

doubling_numbers ([1,2,3,4,5])

#Task 2
odd_list = []
even_list = []
def odd_even_tuple(numbers1):
    for number in numbers1:
        if number % 2 == 1:
            odd_list.append(number)
        else:
            even_list.append(number) 
    print (len(odd_list), len(even_list))


odd_even_tuple([7,8,9,10,11])


# Will submit the rest with the next homework need to study it again as I'm not able to fully get the function returns part