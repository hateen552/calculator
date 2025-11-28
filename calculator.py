print("آلة حاسبة ")

num1 = float(input("ادخل الرقم الأول: "))
op = input("ادخل العملية (+ - * /): ")
num2 = float(input("ادخل الرقم الثاني: "))

if op == "+":
    print("الناتج =", num1 + num2)
elif op == "-":
    print("الناتج =", num1 - num2)
elif op == "*":
    print("الناتج =", num1 * num2)
elif op == "/":
    print("الناتج =", num1 / num2)
else:
    print("عملية غير صحيحة")