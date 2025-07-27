#NESTED FOR LOOP - a For loop inside a For loop commonly used to iterate through a multidimentional collection

# USING RANGE IN FOR LOOP

#example of nested for loop
for x in range(10): #kung ilang beses to ma run
    for y in range(5): # ganon din kung ilang beses to mag run
        print("ako si sean")
    print()

# reading multi-dimensional colections using nested fo loop

# extracting the data
students = [
    ["BSIT",["David","Alenere"]],
    ["BSCS",["jaymar","emman","patrick"]]
]
for course in students:
    print(course[0])
    for person in course[1]:
        print("  -" + person)
    print()
