# importing Numo+py
import numpy as np

# Creating Numpy arrays
#1-D is called Vector
arr1=np.array([1,2,3,4,5])
print(arr1)

#2-D is called Matrix
arr2=np.array([[1,2,3],[4,5,6]])
print(arr2)


#3-D is called Tensor
arr3=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr3)     


#declaring the data type while creating the array as default it will take the data type is float in the array
arr4=np.array([1,2,3,4,5],dtype='float')
print(arr4)
print(arr4.dtype)

#arange is used to create an array with a range of values
arr4=np.arange(0,100,10) #(start,stop,step)
print(arr4)

#reshaping the array
print(arr4.shape)
a=arr4.reshape(5,2) #(rows,columns)
print(a)# Original array will not be changed unless we assign it to a new variable

#Creating an empty array
arr_empty=np.empty((3,2)) #empty array will have random values
print(arr_empty)

#Creating array of zeros
arr0=np.zeros((2,4),dtype='int')
print(arr0)

#Creating array of 1's
arrOne=np.ones((3,2,3))
print(arrOne)

#Creating array with random values between 0 and 1
from numpy import random
arr_ran=random.random(5) #5 random values between 0 and 1
print(arr_ran)

# Creating array of evenly spaced values between a given range
arr_lin=np.linspace(0,10,5) #(start,stop,number of values)
print(arr_lin)

#Creating array of identity matrix
arr_id=np.eye(3) #identity matrix will always be a square matrix
print(arr_id)

#Creating array of diagonal matrix
arr_diag=np.diag([1,2,3,4]) #diagonal matrix will always be a square matrix
print(arr_diag)

#ARRAY ATTRIBUTES
#NDIM
arrDim=np.array([[[1,2,3],[4,5,6],[7,8,9]],[[10,11,12],[13,14,15],[16,17,18]]])
print(arrDim)
print(arrDim.ndim) #No.of dimensions of the array
print(arrDim.shape) #Shape of the array
print(arrDim.size) #Total number of elements in the array
print(arrDim.dtype) #Data type of the array

#Array sorting
arr_sort=np.array([3,2,1,5,4,8,10,6,7,9])
sorted=np.sort(arr_sort)#sort the array in ascending order
print(sorted)

#Sorting the array in descending order
sorted_desc=np.sort(arr_sort)[::-1] #sort the array in descending order
print(sorted_desc)

#Concatenating two arrays
#1-D 
a1=np.array([1,2,3])
a2=np.array([4,5,6])
a3=np.array([7,8,9])
aFinal=np.concatenate([a1,a2,a3]) #concatenate the arrays
print(aFinal)
#2-D
a=np.array([[1,2,3],[4,5,6]])
b=np.array([[7,8,9],[10,11,12]])
c=np.concatenate([a,b],axis=0) #axis=0 means concatenate along rows, axis=1 means concatenate along columns
print(c)

#Converting a 1-D array to 2-D array using np.newaxis
arr1D=np.array([1,2,3,4,5]) 
arr2D=arr1D[np.newaxis,:] #adding a new axis to the array to make it a row vector
print(arr2D.shape)

arr2D=arr1D[:,np.newaxis] #adding a new axis to the array to make it a column vector
print(arr2D.shape)

#converting a 1-D array to 2-D array using reshape
arr1d=np.array([1,2,3,4,5,6,7,8,9,10]) 
arr2d=arr1d.reshape(2,5) #reshaping the array to 5 rows and 2 columns
print(arr2d,arr2d.shape)

#expand_dims() function is used to expand the dimensions of an array
arr_expanded=np.expand_dims(arr1d,axis=0) #adding a new axis to the array to make it a row vector
print(arr_expanded,arr_expanded.shape)

# Indexing and slicing of Numpy arrays
data=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(data)
#indexing
print(data[2,2]) #accessing the element at 2nd row and 1st column
#Slicing
print(data[0:3,1:3])#[Row_start:Row_end,Column_start:Column_end] Row_end and Column_end are exclusive
print(data[0:2,0:3:2]) # To print the elements from 0th row to 1st row and 0th column to 2nd column with a step of 2

#nonzero() function is used to find the indices of non-zero elements in an array
arr_nonzero=np.array([[1,0,0],[0,2,0],[3,0,4]])
print(arr_nonzero)
print(np.nonzero(arr_nonzero))

#Stacking of arrays
stack_1=np.array([[1,2],[2,4]])
stack_2=np.array([[3,4],[5,6]])
#Vertical stacking of arrays
stacked_v=np.vstack((stack_1,stack_2))#stacking the arrays vertically
print(stacked_v)
stacked_h=np.hstack((stack_1,stack_2))#stacking the arrays horizontally
print(stacked_h)

#Splitting of arrays
x=np.arange(1,31).reshape(5,6)
print(x)
splitted=np.hsplit(x,6) #splitting the array into 6 equal parts
print(splitted)
splitted=np.vsplit(x,5) #splitting the array into 5 equal parts
print(splitted)

#Array Operations
arr_op=np.array([[1,2],[3,4]])
ones=np.ones((2,2),dtype='int')

#Addition   
add=ones+arr_op
print(add)
#Subtraction
sub=arr_op-ones
print(sub)
#Multiplication
mul=ones*arr_op 
print(mul)
#Division
div=arr_op/ones
print(div) 
#Broadcasting
arr_b=np.array([[1,2,3],[4,5,6]])   
broadasted=2*arr_b #broadcasting the scalar value to the array
print(broadasted)

#Maximum and Minimum of an array
arr_b=np.array([[1,2,3],[4,5,6]])
print(np.max(arr_b))
print(np.min(arr_b))

#Sum of an array
print(np.sum(arr_b))
#sum of an array in random values
from numpy import random
rand=np.random.random(10)
print(rand)
print(np.sum(rand))
print(np.min(rand, axis=0)) #sum of the array along the rows

#Unique items and counts
a = np.array([11, 11, 12, 13, 14, 15, 16, 17, 12, 13, 11, 14, 18, 19, 20])
unique,counts,indices=np.unique(a, return_counts=True, return_index=True) #return the unique items,counts and their indices in the original array
print(unique, counts, indices)

#2D array unique items and counts
a_2d = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [1, 2, 3, 4]])
unique_rows, indices, occurrence_count = np.unique(a_2d, axis=0, return_counts=True, return_index=True)
print(unique_rows)
print(indices)
print(occurrence_count)

#Transposing and reshaping of arrays
data1=np.array([[1,2,3],[4,5,6]])
data1=data1.reshape(6,1)
print(data1)

arrtrans = np.arange(6).reshape((2, 3))
print(arrtrans)
#T and transpose() are used to transpose the array
print(arrtrans.T) 
print(arrtrans.transpose())

#To reverse an array we can use flip() function
arr_rev = np.array([[1, 2, 3], [4, 5, 6]])
print(arr_rev)
print(np.flip(arr_rev)) #reversing the array along both axes

#Reversing in 2D array along the rows
print(np.flip(arr_rev, axis=0))
#Reversing in 2D array along the columns
print(np.flip(arr_rev, axis=1))
#Reversing at specific indices in 2D array
print(np.flip(arr_rev[1, :])) #reversing the second row
print(np.flip(arr_rev[:, 1])) #reversing the second column

#Reshaping and flattening of arrays
arr_reshape = np.array([[1, 2, 3], [4, 5, 6]])
print(arr_reshape.shape)
flattened=arr_reshape.flatten()#flatten() function is used to flatten the array into a 1D array
print(flattened)
#When you use flatten, changes to your new array won’t change the parent array.
flattened[0]=100
print(flattened)
print(arr_reshape)

#But when you use ravel, the changes you make to the new array will affect the parent array.
rav=arr_reshape.ravel()
rav[0]=99
print(rav)
print(arr_reshape)


#To save and load numpy objects
#Saving numpy as npy file
y = np.array([1, 2, 3, 4, 5, 6])
np.save('my_array.npy', y) #saving the array to a file
#To load the array from the file
loaded_array = np.load('my_array.npy')
print(loaded_array)

#Saving numpy as CSV file
np.savetxt('my_array.csv', y)
loaded_csv = np.loadtxt('my_array.csv')
print(loaded_csv)

