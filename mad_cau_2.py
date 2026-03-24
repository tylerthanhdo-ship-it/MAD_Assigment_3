#Đỗ Quốc Thành HE210717 và Lê Huy Dũng HE211537 
def product(M, N):
    return [
        [M[0][0]*N[0][0] + M[0][1]*N[1][0],
         M[0][0]*N[0][1] + M[0][1]*N[1][1]],

        [M[1][0]*N[0][0] + M[1][1]*N[1][0],
         M[1][0]*N[0][1] + M[1][1]*N[1][1]]
    ]
# Cộng
def add(M, N):
    return [
        [M[0][0] + N[0][0], M[0][1] + N[0][1]],
        [M[1][0] + N[1][0], M[1][1] + N[1][1]]
    ]
#Nhân
def scalar_mult(M, k):
    return [
        [M[0][0]*k, M[0][1]*k],
        [M[1][0]*k, M[1][1]*k]
    ]
# Tính (A - B√7)^n = A_n + B_n√7
def compute(n):
    A = [[1, 3], [2, -1]]
    B = [[2, 1], [1, 4]]

    # đổi thành (A - B√7)
    B = scalar_mult(B, -1)

    A_n = A
    B_n = B

    for i in range(1, n):
        newA = add(product(A_n, A), scalar_mult(product(B_n, B), 7))
        newB = add(product(A_n, B), product(B_n, A))

        A_n = newA
        B_n = newB

    return A_n, B_n
# ================== MAIN ==================
print("===Ý 1: Nhân ma trận===")
M = [[1, 2], [3, 4]]
N = [[5, 6], [7, 8]]
print(product(M, N))   #[[19,22],[43,50]]

print("===Ý 2===")
n = 2

An, Bn = compute(n)

print("A_n:")
for row in An:
    print(row)

print("B_n:")
for row in Bn:
    print(row)