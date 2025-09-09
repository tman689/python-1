def gcd(a, b):
    while b != 0:           
        a, b = b, a % b     
    return a              
if __name__ == "__main__":
    x = int(input("Nhập số thứ nhất: "))
    y = int(input("Nhập số thứ hai: "))
    print("Ước số chung lớn nhất của", x, "và", y, "là:", gcd(x, y))

