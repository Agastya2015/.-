def is_disarium(n):

    str_n = str(n)
    length = len(str_n)
    total_sum = 0
    
    for i in range(length):
        digit = int(str_n[i])
        position = i + 1
        total_sum += digit ** position
        
    return total_sum == n

user_input = input("Enter a number to check: ")

if user_input.isdigit():
    number = int(user_input)
    if is_disarium(number):
        print(f"{number} is a Disarium number.")
    else:
        print(f"{number} is not a Disarium number.")
else:
    print("Invalid input. Please enter a valid integer.")

