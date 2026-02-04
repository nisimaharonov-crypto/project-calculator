"""mat=[[3,5,7,11],[2,3,4,9],[6,8,3,5],[10,13,1,0]]
first_mat=mat[0]
second_mat=mat[1]
third_mat=mat[2]
fourth_mat=mat[3]
total_one=sum(first_mat)
total_two=sum(second_mat)
total_three=sum(third_mat)
total_four=sum(fourth_mat)
print(f"total one: {total_one}")
print(f"total two: {total_two}")
print(f"total three: {total_three}")
print(f"total four: {total_four}")
print("the max num is "f"total one: {total_one}")

first_item=[sublist[0] for sublist in first_mat]
total_first=sum(first_item)
print(f"total first: {total_first}")
second_item=[sublist[1] for sublist in second_mat]
total=sum(second_item)
print(f"total one: {total}")
third_item=[sublist[2] for sublist in third_mat]
total=sum(third_item)
print(f"total one: {total}")"""


"""mat=[[3,5,7,11],[2,3,4,9],[6,8,3,5],[10,13,1,0]]
max_row=0
max_col=0
maxi=0
for i in range(len(mat)):
    sumi=0
    for j in range(len(mat)):
        sumi+=mat[i][j]
    if sumi>maxi:
            maxi=sumi
            max_row=i
print(max_row)"""


"""mat=[[3,5,7,11],[2,3,4,9],[6,8,3,5],[10,13,1,0]]
max_row=0
max_col=0
maxi=0
for j in range(len(mat)):
    sumj=0
    for i in range(len(mat)):
        sumj+=mat[i][j]
        if sumj>maxi:
            maxi=sumj
            max_row=j
print(max_col)"""


"""mat = [[3, 5, 7, 11], [2, 3, 4, 9], [6, 8, 3, 5], [10, 13, 1, 0]]

max_col_index = 0
max_sum = 0

for j in range(len(mat)):
    current_col_sum = 0"""


  # """ for i in range(len(mat)):
    #   """ current_col_sum += mat[i][j]

 
#    if current_col_sum > max_sum:
     #   max_sum = current_col_sum
     #   max_col_index = j

#print("Index of max column:", max_col_index)
#print("Max sum value:", max_sum)"""