num1=int(input('Input the first num: '))
num2=int(input('input the second num: '))
symbols = input('input the symbol which you would like use: ')

for i in range(num1):
    spaces = " " * (num1 - i - 1)
    line = symbols * (2 * i + 1)
    print(spaces + line)

for j in range(num2):
    spaces = " " * (num1 - 1)
    print(spaces + "|")