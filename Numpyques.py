
import numpy as np

# 1. How do you create a NumPy array from the list [1, 2, 3, 4, 5]?
arr = np.array([1, 2, 3, 4, 5])
print("Q1:", arr)


# 2. What is the output of np.array([10, 20, 30, 40])[2]?
arr = np.array([10, 20, 30, 40])
print("Q2:", arr[2])


# 3. Create a NumPy array containing integers from 1 to 10.
arr = np.arange(1, 11)
print("Q3:", arr)


# 4. Create a NumPy array containing five zeros.
arr = np.zeros(5, dtype=int)
print("Q4:", arr)


# 5. Create a 3 x 3 NumPy array containing only ones.
arr = np.ones((3, 3), dtype=int)
print("Q5:\n", arr)


# 6. What is the shape of np.array([[1, 2, 3], [4, 5, 6]])?
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Q6:", arr.shape)


# 7. What is the number of dimensions of np.array([[1, 2], [3, 4], [5, 6]])?
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("Q7:", arr.ndim)


# 8. Given arr = np.array([10, 20, 30, 40, 50]),
# extract the elements from index 1 to index 3.
arr = np.array([10, 20, 30, 40, 50])
print("Q8:", arr[1:4])


# 9. Given arr = np.array([1, 2, 3, 4, 5]),
# multiply every element by 10.
arr = np.array([1, 2, 3, 4, 5])
print("Q9:", arr * 10)


# 10. Find the sum, mean, maximum, and minimum of
# np.array([12, 5, 8, 20, 15]).
arr = np.array([12, 5, 8, 20, 15])
print("Q10 Sum:", np.sum(arr))
print("Q10 Mean:", np.mean(arr))
print("Q10 Maximum:", np.max(arr))
print("Q10 Minimum:", np.min(arr))


# 11. Given arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
# extract only the even numbers.
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Q11:", arr[arr % 2 == 0])


# 12. Sort np.array([5, 2, 8, 1, 9, 3]) in ascending order.
arr = np.array([5, 2, 8, 1, 9, 3])
print("Q12:", np.sort(arr))


# 13. Find the indices of elements greater than 50 in
# np.array([10, 60, 30, 80, 45, 90]).
arr = np.array([10, 60, 30, 80, 45, 90])
print("Q13:", np.where(arr > 50)[0])


# 14. Reshape np.array([1, 2, 3, 4, 5, 6]) into a 2 x 3 array.
arr = np.array([1, 2, 3, 4, 5, 6])
print("Q14:\n", arr.reshape(2, 3))


# 15. Given two arrays [1, 2, 3] and [4, 5, 6],
# perform element-wise addition, subtraction, multiplication, and division.
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print("Q15 Addition:", arr1 + arr2)
print("Q15 Subtraction:", arr1 - arr2)
print("Q15 Multiplication:", arr1 * arr2)
print("Q15 Division:", arr1 / arr2)


# 16. Perform matrix multiplication on
# [[1, 2], [3, 4]] and [[5, 6], [7, 8]].
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
print("Q16:\n", np.matmul(arr1, arr2))


# 17. Find the transpose of [[1, 2, 3], [4, 5, 6]].
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Q17:\n", arr.T)


# 18. Replace all values greater than 3 with 100
# in np.array([1, 2, 3, 4, 5]).
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print("Q18:", arr)


# 19. Create a 5 x 5 array containing numbers from 1 to 25
# and extract the second row and third column.
arr = np.arange(1, 26).reshape(5, 5)
print("Q19 Second row:", arr[1, :])
print("Q19 Third column:", arr[:, 2])


# 20. Given [[10, 20, 30], [40, 50, 60], [70, 80, 90]],
# find the row sums, column sums, overall mean, and elements greater than 45.
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print("Q20 Row sums:", np.sum(arr, axis=1))
print("Q20 Column sums:", np.sum(arr, axis=0))
print("Q20 Overall mean:", np.mean(arr))
print("Q20 Elements greater than 45:", arr[arr > 45])


# 21. Create a NumPy array containing all even numbers from 2 to 20.
arr = np.arange(2, 21, 2)
print("Q21:", arr)


# 22. Create a NumPy array containing 10 equally spaced values between 0 and 1.
arr = np.linspace(0, 1, 10)
print("Q22:", arr)


# 23. Given arr = np.array([3, 7, 2, 9, 4, 8]),
# find the index of the maximum value.
arr = np.array([3, 7, 2, 9, 4, 8])
print("Q23:", np.argmax(arr))


# 24. Given arr = np.array([10, 20, 30, 40, 50]),
# reverse the array.
arr = np.array([10, 20, 30, 40, 50])
print("Q24:", arr[::-1])


# 25. Find the unique values in np.array([1, 2, 2, 3, 4, 4, 5]).
arr = np.array([1, 2, 2, 3, 4, 4, 5])
print("Q25:", np.unique(arr))


# 26. Count how many elements are greater than 25
# in np.array([10, 30, 15, 40, 25, 50]).
arr = np.array([10, 30, 15, 40, 25, 50])
print("Q26:", np.count_nonzero(arr > 25))


# 27. Convert the following 1D array into a 3 x 3 array:
# np.array([1, 2, 3, 4, 5, 6, 7, 8, 9]).
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("Q27:\n", arr.reshape(3, 3))


# 28. Flatten the array [[1, 2], [3, 4], [5, 6]] into a 1D array.
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("Q28:", arr.flatten())


# 29. Concatenate np.array([1, 2, 3]) and np.array([4, 5, 6]).
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print("Q29:", np.concatenate((arr1, arr2)))


# 30. Split np.array([1, 2, 3, 4, 5, 6]) into three equal parts.
arr = np.array([1, 2, 3, 4, 5, 6])
parts = np.split(arr, 3)
print("Q30:", parts)


# 31. Find the standard deviation of np.array([10, 20, 30, 40, 50]).
arr = np.array([10, 20, 30, 40, 50])
print("Q31:", np.std(arr))


# 32. Find the variance of np.array([2, 4, 6, 8, 10]).
arr = np.array([2, 4, 6, 8, 10])
print("Q32:", np.var(arr))


# 33. Given arr = np.array([1, 2, 3, 4, 5]),
# calculate the cumulative sum.
arr = np.array([1, 2, 3, 4, 5])
print("Q33:", np.cumsum(arr))


# 34. Given arr = np.array([1, 2, 3, 4, 5]),
# calculate the cumulative product.
arr = np.array([1, 2, 3, 4, 5])
print("Q34:", np.cumprod(arr))


# 35. Replace all odd numbers with -1 in np.array([1, 2, 3, 4, 5, 6, 7]).
arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 != 0] = -1
print("Q35:", arr)


# 36. Find the maximum value in each row of [[1, 5, 3], [8, 2, 6], [4, 9, 7]].
arr = np.array([[1, 5, 3],
                [8, 2, 6],
                [4, 9, 7]])
print("Q36:", np.max(arr, axis=1))


# 37. Find the minimum value in each column of [[5, 2, 8], [1, 7, 3], [6, 4, 9]].
arr = np.array([[5, 2, 8],
                [1, 7, 3],
                [6, 4, 9]])
print("Q37:", np.min(arr, axis=0))


# 38. Create a 4 x 4 identity matrix using NumPy.
arr = np.eye(4, dtype=int)
print("Q38:\n", arr)


# 39. Generate a 3 x 3 matrix of random integers between 1 and 20.
arr = np.random.randint(1, 21, size=(3, 3))
print("Q39:\n", arr)


# 40. Given two NumPy arrays, find the elements that are common to both arrays.
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([3, 4, 5, 6, 7])
print("Q40:", np.intersect1d(arr1, arr2))



# 1 to 10 questions

students = np.array([
    [18, 95, 85],
    [19, 82, 78],
    [17, 75, 92],
    [20, 65, 70],
    [18, 90, 68]
])

# Column positions:
# Age = 0, Math Marks = 1, Science Marks = 2


# Exercise 1. Get the shape of the matrix.
print("Exercise 1:", students.shape)


# Exercise 2. Find the average age of students.
print("Exercise 2:", np.mean(students[:, 0]))


# Exercise 3. Extract the Math marks of all students.
print("Exercise 3:", students[:, 1])


# Exercise 4. Find the highest Science mark.
print("Exercise 4:", np.max(students[:, 2]))


# Exercise 5. Get the details of the student who scored more than 90 in Math.
print("Exercise 5:\n", students[students[:, 1] > 90])


# Exercise 6. Increase the Math marks of all students by 5.
students[:, 1] += 5
print("Exercise 6:\n", students)


# Exercise 7. Find how many students are younger than 19.
print("Exercise 7:", np.count_nonzero(students[:, 0] < 19))


# Exercise 8. Calculate the average marks in each subject (column-wise mean).
print("Exercise 8:", np.mean(students[:, 1:3], axis=0))


# Exercise 9. Get the data of students who scored at least 80 in both subjects.
print("Exercise 9:\n", students[
    (students[:, 1] >= 80) & (students[:, 2] >= 80)
])


# Exercise 10. Replace all Science marks below 75 with 0.
students[students[:, 2] < 75, 2] = 0
print("Exercise 10:\n", students)
