# Problem: Same as yesterday, 12/18/26, but with O(n) time complexity
# Write a function calculate(expression) that evaluates a string containing non-negative integers 
# and the operators +, -, *, /, and returns the result as an int. Multiplication and division happen before 
# addition and subtraction, and operators of equal precedence go left to right. 
# Division is integer division (/ truncates, so 7/2 is 3).

def calculate(expression : str) -> int:
    # Variables
    output : list[str] = [] # Stack of terms and operators. A list since some numbers are longer than 1 character
    i = 0
    # Helper Functions
    # The top 3 stack should be in the form ["x", "+", "y"]
    def evaluate_top_operator():
        nonlocal output
        operand2 = int(output.pop())
        old_operator = output.pop()
        operand1 = int(output.pop())
        if old_operator == "+": output.append(str(operand1 + operand2))
        elif old_operator == "-": output.append(str(operand1 - operand2))
        elif old_operator == "*": output.append(str(operand1 * operand2))
        elif old_operator == "/": output.append(str(int(operand1 / operand2))) # Divides then truncates the float then turns it into a string
    # Works better than isdigit() since it counts negative numbers. Also filters out whitespace
    def is_number(term : str):
        try: 
            int(term)
            return True
        except ValueError:
            return False
    def is_operator(term : str):
        return term in ["+", "-", "*", "/"]
    # Function Core 
    while i < len(expression):
        char = expression[i]
        if char == "+" or char == "-": # Evaluate all previous operators
            while len(output) > 2: evaluate_top_operator()
            output.append(char)
        elif char == "*" or char == "/": # Evaluate previous multiplication or division operators
            if len(output) > 2 and (output[-2] == "*" or output[-2] == "/"): evaluate_top_operator()
            output.append(char)
        elif is_number(char) and len(output) == 0: output.append(char) # First term. Needed output[-1] is an error for an empty list
        elif is_number(char) and is_number(output[-1]): output[-1] += char # Handles multi-digit numbers
        elif is_number(char) and output[-1] == "-" and is_operator(output[-2]): output[-1] += char # Handles negative numbers aka unary "-"
        elif is_number(char): output.append(char) # Appends new term
        i += 1
    # Evaluates any remaining operators. Should end with only 1 remaining term
    while len(output) > 2: evaluate_top_operator()
    return int(output[0])

def calculate_paren(expression : str) -> int:
    # Variables
    output : list[str] = [] # Stack of terms and operators
    i = 0
    # Helper Functions
    # The top 3 stack should be in the form ["x", "+", "y"]
    def evaluate_top_operator():
        nonlocal output
        operand2 = int(output.pop())
        old_operator = output.pop()
        operand1 = int(output.pop())
        if old_operator == "+": output.append(str(operand1 + operand2))
        elif old_operator == "-": output.append(str(operand1 - operand2))
        elif old_operator == "*": output.append(str(operand1 * operand2))
        elif old_operator == "/": output.append(str(int(operand1 / operand2))) # Divides then truncates the float then turns it into a string
    # Works better than isdigit() since it counts negative numbers. Also filters out whitespace
    def is_number(term : str):
        try: 
            int(term)
            return True
        except ValueError:
            return False
    def is_operator(term : str):
        return term in ["+", "-", "*", "/"]
    # Function Core 
    parenthese_locations : list[int] = []
    while i < len(expression):
        char = expression[i].strip()
        if char == "": pass
        elif char == "(": 
            parenthese_locations.append(len(output))
            output.append(char)
        elif char == ")": 
            while len(output) > 2 and output[-2] != "(": evaluate_top_operator()
            output.pop(parenthese_locations.pop())
        elif len(output) == 0: output.append(char) # First term. Needed since output[-1] is an error for an empty list
        elif is_number(char) and len(output) == 1 and output[-1] == "-": output[-1] += char # In case the first term is a negative number
        elif output[-1] == "(" or (len(output) > 1 and output[-2] == "("): 
            if is_operator(char): output.append(char)
            elif output[-1] == "(": output.append(char) # Same logic as for the first term of the expression
            elif is_number(char) and output[-1] == "-": output[-1] += char # In case the first term is a negative number
            elif is_number(char) and is_number(output[-1]): output[-1] += char # Handles multi-digit numbers
            elif is_number(char) and output[-1] == "-" and is_operator(output[-2]): output[-1] += char # Handles negative numbers aka unary "-"
            elif is_number(char): output.append(char) # Appends new term
        elif char == "+" or char == "-": # Evaluate all previous operators
            while len(output) > 2 and output[-2] != "(": evaluate_top_operator()
            output.append(char)
        elif char == "*" or char == "/": # Evaluate previous multiplication or division operators
            if len(output) > 2 and (output[-2] == "*" or output[-2] == "/"): evaluate_top_operator()
            output.append(char)
        elif is_number(char) and is_number(output[-1]): output[-1] += char # Handles multi-digit numbers
        elif is_number(char) and output[-1] == "-" and is_operator(output[-2]): output[-1] += char # Handles negative numbers aka unary "-"
        elif is_number(char): output.append(char) # Appends new term
        i += 1
    # Evaluates any remaining operators. Should end with only 1 remaining term
    while len(output) > 2: evaluate_top_operator()
    return int(output[0])

print("Spec examples")
print(calculate("3+2*2"), "expected 7")
print(calculate(" 3/2 "), "expected 1")
print(calculate(" 3+5 / 2 "), "expected 5")
print(calculate("10-2-3"), "expected 5")
print(calculate("100/10/5"), "expected 2")
print(calculate("12/4*3"), "expected 9")
print(calculate("5-10"), "expected -5")
print(calculate("42"), "expected 42")

print("Edge cases")
print(calculate("2*3*4"), "expected 24")
print(calculate("14-3*2"), "expected 8")
print(calculate("2*3+4*5"), "expected 26")
print(calculate("1-1+1"), "expected 1")
print(calculate("1+2*3-4/2"), "expected 5")
print(calculate("0*5+3"), "expected 3")
print(calculate("8/3*3"), "expected 6")
print(calculate("10 - 2 * 3 + 8 / 4"), "expected 6")
print(calculate("2+3*4-5*6/3+1"), "expected 5")
print(calculate(" 42 "), "expected 42")
print(calculate("1000000*1000000"), "expected 1000000000000")

print("Bonus: calculate_paren")
print(calculate_paren("2*(3+4)"), "expected 14")
print(calculate_paren("(1+2)*(3+4)"), "expected 21")
print(calculate_paren("2*(3+(4-1))"), "expected 12")
print(calculate_paren("10/(2+3)"), "expected 2")
print(calculate_paren("((7))"), "expected 7")
print(calculate_paren("(2+3)*4-6/(1+1)"), "expected 17")
print(calculate_paren("100/(5*(1+1))"), "expected 10")
print(calculate_paren("3-(2-1)"), "expected 2")
print(calculate_paren("1+2*3"), "expected 7")
print(calculate_paren("1+((2)*3)"), "expected 7")
print(calculate_paren("1+((2+5)*3)"), "expected 22")
print(calculate_paren("2*(1-3)"), "expected -4")
print(calculate_paren(" 3/2 "), "expected 1")
print(calculate_paren("-3+2 "), "expected -1")
print(calculate_paren("1+(-3+2)"), "expected 0")