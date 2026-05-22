def multiply_matrix(a,b):
    result = []

    for i in range(len(a)):
        row = []

        for j in range(len(b[0])):
            total = 0

            for k in range(len(b)):
                total += a[i][k] * b[k][j]

            row.append(total)

        result.append(row)

    return result

print("matrix multiplication")

A=[[1,2],
   [3,4]]

B=[[5,6],
   [7,8]]

print(multiply_matrix(A,B))