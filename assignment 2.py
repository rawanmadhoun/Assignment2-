math_mark = int(input("math mark: "))
if math_mark>= 50:
    print("Pass")
else:
    print ("Fail")

science_mark = int(input("science mark:") ) 
if science_mark>= 50:
    print("Pass")
else:
    print ("Fail")
history_mark = int(input("histroy mark:"))
if history_mark>= 50:
    print("Pass")
else:
    print ("Fail") 
geography_mark = int(input("geography_mark:"))
if geography_mark>= 50:
    print("Pass")
else:
    print ("Fail")
english_mark = int(input("english_mark:"))
if english_mark>= 50:
    print("Pass")
else:
    print ("Fail")
final_average = (math_mark + science_mark + history_mark + geography_mark + english_mark) /5
95
if final_average>=85:
    print("Excellent")
if 75<=final_average<=84:
    print("Very Good") 
if 65<=final_average<=74: 
    print(" Good")      
if 50<=final_average<=64: 
    print(" Pass") 
if final_average<50:
    print("Excellent")
if (final_average >=85 and math_mark >=80) or (final_average<85 and math_mark>=90): 
    print("student can join the competition")
else:
    print ("student can not join the competition")

