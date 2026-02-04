"""rd = [
 [" ", " ", "O"],
 ["X", "X", " "],
 [" ", " ", "O"]
    ]
print(rd[1][1])
rd[1][2] = "X"
print(rd[1][1])
print(rd)"""

"""m= [
 [3, 1, 4],
 [1, 5, 9],
 [2, 6, 5]
]
total=sum(sum(row)for row in m)
print(total)"""

"""import math
user_input = input(": ").split()
length = len(user_input)
root = math.isqrt(length)
if root * root != length:
    print(f"-{length} ")
    print(f" {root * root} {(root + 1) ** 2} .")
else:
    print("--- yor lst---")
    for i in range(0, length, root):
        row = user_input[i: i + root]
        print(*row)"""


"""my_mat=[[1,2,3,4],[1,2,3,4]]
my_sum=[sum(col)for col in zip (*my_mat)]
print(my_sum)"""

"""def transpose_matrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    transposed = []
    for _ in range(cols):
        transposed.append([0] * rows)
    for i in range(rows):
        for j in range(cols):
            transposed[j][i] = matrix[i][j]

    return transposed
original = [
    [1, 2, 3],
    [4, 5, 6]
]

result = transpose_matrix(original)

print("oregenal matrix:")
for row in original:
    print(row)

print("\nnew matrix:")
for row in result:
    print(row)"""

"""num=int(input("enter a number: "))
transposed=[]
for i in range(num):
    row=[]
    for j in range(num):
        if (i+j) % 2==0:
            row.append(0)
        else:
            row.append(1)
    transposed.append(row)

    for r in transposed:
     print(r)"""





"""board = [
    ["_", "_", "_"],
    ["_", "_", "_"],
    ["_", "_", "_"]
]

print("Welcome to Tic Tac Toe!")
while True:
    for r in board:
        print(r)
    print("\nNew Turn:")
    row = int(input("Choose row (0, 1, 2): "))
    col = int(input("Choose col (0, 1, 2): "))
    symbol = input("Type 'x' or 'o': ")
    board[row][col] = symbol
    if board[row][0] == symbol and board[row][1] == symbol and board[row][2] == symbol:
        print("You win!")
        for r in board:
            print(r)
        break

    if board[col][0] == symbol and board[col][1] == symbol and board[col][2] == symbol:
        print("Next turn...")"""


#לא מספיק דו ממדי כי יש שלוש ממדים מיקום,יום,שעה

schedule = [

    [
        ["Coding", "Math"],
        ["English", "Coding"] 
    ],


    [
        ["Math", "Coding"],
        ["Coding", "English"]
    ]
]


print(schedule[_][_][_])







