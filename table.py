# text = "Hello, World!"
# vowels = "AEIOU"
# ch = 0
# if ch in text :
#     ch+1
#     print("The character is present in the string.")


# 1st = [5, 12, 35, 656, 95, 63, 41, 50]
# no_5 =[]
# for i in 1st:
#     if i%5 == 0:
#        no_5.append(i)
#     print("no divided by 5 =", no_5)


# lst = [10, 20, 15, 30, 10]
# unique _lst = list(set(lst))
# print(unique_lst)



# # find leap year
# year = [2016,2024,2012,2011,2014,2018]
# j =[]
# for i in year :
#     if i%4 == 0 and i % 100 != 0: 
#      j.append(i)
# print(j)



# print triangle 

# for row in range (1,6):
#     for num in range(row):
#         print(num,end = " ")
#     print("\n")



# num = 0
# n = int(input("Enter a number : "))
# for i in range[1, n+1]:
#     sum += 1
#     print[sum]



# lst = [10, 5, 55, 89]
# largest = lst[0]
# for num in lst:
#     if num > largest
#     largest = num
# print



# lst = [1, 10, 20, 30, 777, 0]
# no = lst[0]
# for num in lst:
#     if num < no:
#         no = num
# print("Smallest no =", no)        



# lst = [2, 13, 14, 15, 16, 20, 30]
# for odd in lst:
#     if odd % 2 != 0:
#         print(odd)

# def addition(num1, num2):
#     sum = num1 + num2
#     print("sum = ", sum)

# num1=10
# num2=20

# addition(num1, num2)    



# Area of circle
# r = int(input("Enter radius of circle: "))
# def area_of_circle(radius):
#     return 3.14 * radius * radius
# print("Area of circle is: ", area_of_circle(r))


# def interest(principal, rate, time):
#     interest = (principal * rate * time)/100
#     total_amount = principal + interest
#     print("interest =", interest)
#     print("total amount = ", total_amount)

#     interest(10000, 5, 10)


# def intrest(principal, rate, time):
#     intrest =(principal * rate * time) / 100
#     total_amount = principal + intrest
#     print("intrest =", intrest)
#     print("Total amount after=",total_amount)

# intrest(1000, 5, 2)


p = 1000
t = 2
def cal_interest(p, t, r = 20):
    result = (p*r*t) / 100
    print("Interest")