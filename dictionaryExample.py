student_dict = {
    "roll_no" : 12,
    "name" : "ram",
    "std" : 9,
    "marks" : 90
}

print(student_dict)

roll = student_dict["roll_no"]
print("Roll No", roll)

roll_get = student_dict.get("roll_no")
print("by using get function roll no =", roll_get)

student_dict["school"] = "Saraswati"
print(student_dict)


# world = {
#     "countries" : "India, Japan, Thailand, Russia",
#     "capital" : "Delhi, Tokyo, Bangkok, Moscow"
# }
# def get_capital(countries):
#     capital = countries.get(country)
#     print("capital =", capital)

# get_capital(countries, "India")    



#create a student dictionary
std_dict = {
    "name" : "krish",
    "roll_no" : 45,
    "marks" : 78
}

def getmarks(std_dict):
    marks = std_dict.get(marks)
    print("marks = ",marks)

    getmarks(std_dict, 100)



    