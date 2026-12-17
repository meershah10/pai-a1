import numpy as np

try:
    data = np.loadtxt(
        "students.csv",
        delimiter=",",
        skiprows=1,
        dtype=int
    )

    print("Data loaded successfully!")
    print(data)

except FileNotFoundError:
    print("Error: students.csv file was not found.")

# Part (d): Inspect the array

print("\n========== PART (d) ==========")

print("Shape:", data.shape)
print("Dimensions:", data.ndim)
print("Size:", data.size)
print("Data Type:", data.dtype)

# Extract four mark columns
marks = data[:, 1:5]

print("Marks Array:")
print(marks)


# Part (e): Indexing and Slicing

print("\n========== PART (e) ==========")

# 1. Complete row of 10th student
print("10th Student:")
print(data[9])

# 2. First 5 rows
print("\nFirst 5 Rows:")
print(data[:5])

# 3. Midterm and final marks of last 5 students
print("\nLast 5 Students - Midterm and Final:")
print(data[-5:, 3:5])

# 4. Final marks of every 4th student
print("\nFinal Marks of Every 4th Student:")
print(data[::4, 4])

# 5. Rows 11 to 20 with quiz and midterm
print("\nRows 11 to 20 - Quiz and Midterm:")
print(data[10:20, [1, 3]])

# Part (f): Statistics

print("\n========== PART (f) ==========")

print("Mean:", np.mean(marks, axis=0))

print("Median:", np.median(marks, axis=0))

print("Standard Deviation:", np.std(marks, axis=0))

print("Highest Marks:", np.max(marks, axis=0))

print("Lowest Marks:", np.min(marks, axis=0))

# Part (g): Totals and Results

print("\n========== PART (g) ==========")

weights = np.array([0.20, 0.10, 0.30, 0.40])

totals = np.dot(marks, weights)

print("Weighted Totals:")
print(totals)

print("Highest Total:", np.max(totals))
print("Lowest Total:", np.min(totals))
print("Average Total:", np.mean(totals))

passed = np.sum(totals >= 50)

print("Number of Passed Students:", passed)

topper_position = np.argmax(totals)

topper_id = data[topper_position, 0]

print("Topper Student ID:", topper_id)

# Part (h): Reshape, Stack and Split

print("\n========== PART (h) ==========")

# Reshape totals into a column
total_column = totals.reshape(-1, 1)

# Add totals as the last column
new_data = np.hstack((data, total_column))

print("New Array with Total Column:")
print(new_data)

# Split into two equal halves
first_half, second_half = np.vsplit(new_data, 2)

# Calculate average totals
average_first = np.mean(first_half[:, -1])
average_second = np.mean(second_half[:, -1])

print("First Half Average Total:", average_first)
print("Second Half Average Total:", average_second)

if average_first > average_second:
    print("First half has a higher average total.")

elif average_second > average_first:
    print("Second half has a higher average total.")

else:
    print("Both halves have equal average totals.")