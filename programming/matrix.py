# row = 3
# col = 3

# # Matrix 1
# matrix1 = []
# for i in range(row):
#     l1 = []
#     for j in range(col):
#         l1.append(int(input('Enter Matrix1 Elem: ')))
#     matrix1.append(l1)

# # Matrix 2
# matrix2 = []
# for i in range(row):
#     l1 = []
#     for j in range(col):
#         l1.append(int(input('Enter Matrix2 Elem: ')))
#     matrix2.append(l1)

# # Addition with transpose
# result = []
# for i in range(row):
#     temp = []
#     for j in range(col):
#         temp.append(matrix1[i][j] + matrix2[j][i])
#     result.append(temp)

# print("Addition Result:")
# for r in result:
#     print(r)

# # Matrix multiplication
# mul = []
# for i in range(row):
#     temp = []
#     for j in range(col):
#         s = 0
#         for k in range(col):
#             s += matrix1[i][k] * matrix2[k][j]
#         temp.append(s)
#     mul.append(temp)

# print("Multiplication Result:")
# for row in mul:
#     print(row)


# diagonal elems..
list2 = [[29, 21, 14],
[65, 51, 38],
[101, 81, 62]]

# sum1,sum2 = 0,0
# for i in range(len(list2)):
#     for j in range(len(list2[i])):
#         if i == j:
#             print(list2[i][j],end=' ')
#             sum1 += list2[i][j]
#         elif (i+j) == len(list2) - 1:
#             print(list2[i][j],end=' ')
#             sum2 += list2[i][j]

# print('sum of primary diagonal',sum1)
# print('sum of secondary diagonal',sum2)
# print('difference',abs(sum1-sum2))


# transpose
list3 = [[29, 21, 14],
[65, 51, 38]]
row = len(list3)
col = len(list3[1])

result = [[0 for j in range(row)] for i in range(col)]
for i in range(col):
    for j in range(row):
        result[i][j] = list3[j][i]

transpose = []
for i in range(col):
    temp = []
    for j in range(row):
        temp.append(list3[j][i])
    transpose.append(temp)

print(transpose)

# progrm to accet option from user input 
# options like 1 & 2 only, if option is 1 display respective row elems.. based on user input
# if option is true display column elems based on user