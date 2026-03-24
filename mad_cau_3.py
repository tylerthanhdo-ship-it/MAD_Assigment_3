#Đỗ Quốc Thành HE210717 và Lê Huy Dũng HE211537 
def knight_related_positions(i, j, n, m):
    """
    Input:
        i, j: vị trí hiện tại (hàng, cột)
        n, m: kích thước ma trận A (n hàng, m cột)
    Output:
        danh sách các vị trí knight-related hợp lệ
    """
    # 8 hướng di chuyển của quân mã
    directions = [
        (2, 1), (2, -1),
        (-2, 1), (-2, -1),
        (1, 2), (1, -2),
        (-1, 2), (-1, -2)
    ]
    result = []
    for dx, dy in directions:
        new_i = i + dx
        new_j = j + dy
 #nằm trong ma trận không
        if 1 <= new_i <= n and 1 <= new_j <= m:
            result.append((new_i, new_j))
    return result
# =====TEST=====
n, m = 8, 8  
i, j = 1, 1

print(knight_related_positions(i, j, n, m))