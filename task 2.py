
{"Ali": 85, "Sara": 92, "John": 70}
highest_name = "Sara"
highest_mark = 92

lowest_name = "Sara"
lowest_mark = 92

total = 0
count = 0

# Loop through the dictionary
for name in students:
    mark = students[name]
    
    # 1. Add to total for average
    total = total + mark
    count = count + 1
    
    # 2. Check if this mark is higher than our current highest
    if mark > highest_mark:
        highest_mark = mark
        highest_name = name
        
    # 3. Check if this mark is lower than our current lowest
    if mark < lowest_mark:
        lowest_mark = mark
        lowest_name = name

# Calculate the average
average = total / count

print("Highest:", highest_name, highest_mark)
print("Lowest:", lowest_name, lowest_mark)
print("Average:", average)