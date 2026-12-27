import numpy as np

arr = np.array([[75, 65, 24],
                [72, 91, 69],
                [54, 25, 48],
                [54, 67, 92],
                [59, 67, 38]])

# arr = np.random.randint(low = 0, high = 100 , size =(5,3)) #for practice on random data

subject_totals = np.sum(arr,axis=0) # har subject ke total marks
print("subjects wise total marks: = \n", subject_totals)

student_totals = np.sum(arr,axis=1) # har student ke total marks
print("students wise total marks: = \n", student_totals)

subject_average = subject_totals/5 # average marks for each subject
print("Average marks of subjects: = \n", subject_average)

highest_marks = np.max(arr , axis = 0) # from every subject
print(" highest marks: = ", highest_marks)

lowest_marks = np.min(arr , axis = 0) # from every subject
print("lowest marks: = ", lowest_marks)

students_above_200 = arr[(student_totals > 200)]
print("student total above 200: = \n", students_above_200)

index = np.argsort(student_totals)[::-1]

sorted_students = arr[index]

print("sorted array: = \n", sorted_students)
