num1=float(input("Enter the first number  "))
num2=float(input("Enter the second number  "))

oprt=input("Enter an operator; +,-,* or /")

if oprt=="+":
    sum_result=num1+num2
    print(f"Your sum is {sum_result}")
elif oprt=="-":
    sub_result=num1-num2
    print(f"Your sum is {sub_result}")
elif oprt=="*":
    mul_result=num1*num2
    print(f"Your sum is {mul_result}")
elif oprt=="/":
    if num2!=0:
        div_result=num1/num2
        print(f"Your sum is {div_result}")
    else:
        print("Error! you cannot divide by a zero!")
else:
    print("Please enter the right symbol")