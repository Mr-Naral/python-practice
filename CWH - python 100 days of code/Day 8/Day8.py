# Day 8
var = "Welcome to Day 8"
print(var)


day8content='''Calci-Problem Solution'''
print(day8content)


#program - mine own solution
num1= int(input("Enter your first number: "))
num2= int(input("Enter your second number: "))
operator = input('''
Enter your operator(
\n+ - for Addition
\n- - for Substraction
\n/ - for Division
\n* - for Mulitplication
\n** -for Power function
\n// -for Power function
\n% - for Power function
)your choice: ''')
match(operator):
 case '+':
    print(num1+num2)
 case '-':
    print(num1-num2)
 case '*':
    print(num1*num2)
 case '**':
    print(num1**num2)
 case '/':
    print(num1+num2)
 case '//':
    print(num1//num2)
 case '%':
    print(num1%num2)
 







print('--------------------------------------------------')
