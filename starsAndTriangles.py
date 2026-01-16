rows = 5
for i in range (7):
    print("*" *( i + 1))

# 1. Right Angle Triangle
print("\n1. Right Angle Triangle")
for i in range(1, rows+1):
    print("*" * i)

# 2. Inverted Right Angle Triangle
print("\n2. Inverted Right Angle Triangle")
for i in range(rows, 0, -1):
    print("*" * i)

#another method
for i in range(7,0,-1):
    print("*" * i)

# 3. Right-Aligned Triangle
print("\n3. Right-Aligned Triangle")
for i in range(1, rows+1):
    print(" " * (rows-i) + "*" * i)

# 4. Pyramid
print("\n4. Pyramid")
for i in range(1, rows+1):
    print(" " * (rows-i) + "*" * (2*i - 1))

# # 5. Inverted Pyramid
# print("\n5. Inverted Pyramid")
# for i in range(rows, 0, -1):
#     print(" " * (rows-i) + "*" * (2*i - 1))

# # 6. Diamond
# print("\n6. Diamond")
# for i in range(1, rows+1):
#     print(" " * (rows-i) + "*" * (2*i - 1))
# for i in range(rows-1, 0, -1):
#     print(" " * (rows-i) + "*" * (2*i - 1))

# # 7. Hollow Pyramid
# print("\n7. Hollow Pyramid")
# for i in range(1, rows+1):
#     if i == rows:
#         print("*" * (2*i - 1))
#     else:
#         print(" " * (rows-i) + "*" + " " * (2*i - 3) + ("*" if i > 1 else ""))

# # 8. Hollow Diamond
# print("\n8. Hollow Diamond")
# for i in range(1, rows+1):
#     if i == 1:
#         print(" " * (rows-i) + "*")
#     else:
#         print(" " * (rows-i) + "*" + " " * (2*i - 3) + "*")
# for i in range(rows-1, 0, -1):
#     if i == 1:
#         print(" " * (rows-i) + "*")
#     else:
#         print(" " * (rows-i) + "*" + " " * (2*i - 3) + "*")

