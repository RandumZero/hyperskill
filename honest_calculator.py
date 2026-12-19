#---Functions
def set_type(value):
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value

def is_one_digit(value):
    if value > -10 and value < 10 and value.is_integer():
        output = True
    else:
        output = False
    return output

#---Variables
msg_0 = "Enter an equation"
msg_1 = "Do you even know what numbers are? Stay focused!"
msg_2 = "Yes ... an interesting math operation. You've slept through all classes, haven't you?"
msg_3 = "Yeah... division by zero. Smart move..."
msg_4 = "Do you want to store the result? (y / n):"
msg_5 = "Do you want to continue calculations? (y / n):"
msg_6 = " ... lazy"
msg_7 = " ... very lazy"
msg_8 = " ... very, very lazy"
msg_9 = "You are"
msg_10 = "Are you sure? It is only one digit! (y / n)"
msg_11 = "Don't be silly! It's just one number! Add to the memory? (y / n)"
msg_12 = "Last chance! Do you really want to embarrass yourself? (y / n)"

#---Main
memory = float(0)

while True:
    print(msg_0)
    calc = input()

    x, oper, y = calc.split()

    x = set_type(x)
    y = set_type(y)

    if x == "M":
        x = memory
    if y == "M":
        y = memory

    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        if oper in ("+", "-", "*", "/"):

            msg = ""
            if is_one_digit(x) and is_one_digit(y):
                msg = msg + msg_6
            if x == 1 or y == 1 and oper == "*":
                msg = msg + msg_7
            if x == 0 or y == 0 and (oper == "*" or oper == "+" or oper == "="):
                msg = msg + msg_8
            if msg != "":
                msg = msg_9 + msg
                print(msg)

            match oper:
                case "+":
                    result = (float(x + y))
                case "-":
                    result = (float(x - y))
                case "*":
                    result = (float(x * y))
                case "/":
                    if y !=0:
                        result = (float(x / y))
                    else:
                        print(msg_3)
                        continue


        print(result)
        print(msg_4)
        answer = input()

        if answer == "y":
            test = is_one_digit(result)
            if test:
                msg_index = 10
                while True:
                    msg = f"msg_{msg_index}"
                    answer = input(globals()[msg])
                    if answer == "y":
                        if msg_index < 12:
                            msg_index += 1
                        else:
                            memory = result
                            break
                    elif answer == "n":
                        break
                    else:
                        continue
            else:
                memory = result


        while True:
            print(msg_5)
            answer = input()
            if answer == "y":
                break
            elif answer == "n":
                exit()
        else:
            print(msg_2)
    else:
        print(msg_1)

