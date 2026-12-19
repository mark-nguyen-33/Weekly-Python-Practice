# Problem: Write a function calculate(expression) that evaluates a string containing non-negative integers 
# and the operators +, -, *, /, and returns the result as an int. Multiplication and division happen before 
# addition and subtraction, and operators of equal precedence go left to right. 
# Division is integer division (/ truncates, so 7/2 is 3).
def calculate(expression : str) -> int:
    # Variables
    terms : list[str] = [] # List of strings because each element is a term and some terms are multiple chars
    # Helper Functions
    def multiply(factors : list[str]) -> list[str]: # Factors are in the form ["x", "*", "y"]
        factor_1 : int = int(factors[0])
        factor_2 : int = int(factors[2])
        return [str(factor_1 * factor_2)]
    def divide(factors : list[str]) -> list[str]:
        factor_1 : int = int(factors[0])
        factor_2 : int = int(factors[2])
        return [str(int(factor_1 / factor_2))]
    def add(factors : list[str]) -> list[str]:
        factor_1 : int = int(factors[0])
        factor_2 : int = int(factors[2])
        return [str(factor_1 + factor_2)]
    def subtract(factors : list[str]) -> list[str]:
        factor_1 : int = int(factors[0])
        factor_2 : int = int(factors[2])
        return [str(factor_1 - factor_2)]
    def evaluate_operator(index : int, operation):
        nonlocal terms
        left = terms[0:index-1]
        right = terms[index+2:len(terms)]
        result = operation(terms[index-1:index+2])
        terms = left + result + right
    def is_operator(term : str) -> bool:
        return term in ["+", "-", "*", "/"]
    def is_number(term : str) -> bool:
        try:
            int(term)
            return True
        except ValueError:
            return False
    # Funtion Core
    # Makes the list of terms
    j = 0
    while j < len(expression):
        char : str = expression[j].strip()
        if len(char) == 0: pass # Whitespace
        elif is_operator(char): terms.append(char) # Any operator
        elif len(terms) == 0: terms.append(char) # First term
        elif is_number(terms[-1]): terms[-1] += char # Multi-digit term
        elif terms[-1] == "-" and is_operator(terms[-2]): terms[-1] += char # Negative numbers/Uniary '-'
        elif len(char) > 0: terms.append(char) # Digit
        j += 1
    # Evaluates all '*' and '/' operators left to right
    i = 0
    while i < len(terms): 
        if terms[i] == "*": evaluate_operator(i, multiply)
        elif terms[i] == "/": evaluate_operator(i, divide)
        else: i += 1
    # Evaluates remaining '+' and '-' operators left to right
    i = 0
    while i < len(terms): 
        if terms[i] == "+": evaluate_operator(i, add)
        elif terms[i] == "-": evaluate_operator(i, subtract)
        else: i += 1
    return int(terms[0])


def calculate_paren(expression : str) -> int:
    terms : list[str] = [] # After all parentheses have been evaluated
    i = 0
    # Creates the terms by evaluating expressions in parentheses
    while i < len(expression):
        char : str = expression[i]
        if char == "(": # Evaluates the expression in the parentheses, adds it to terms, then moves past it
            terms += str(calculate_paren(expression[i+1:]))
            skips = 1 # Counts the numbers of parentheses to pass over
            while skips > 0: 
                i += 1
                if expression[i] == "(": skips += 1
                elif expression[i] == ")": skips -= 1
        elif char == ")": break # An inner call stops at the closing parentheses leaving the rest for the outer call
        else: terms += char 
        i += 1
    return calculate("".join(terms))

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
print(calculate_paren("1+((2)*3))"), "expected 7")
print(calculate_paren("1+((2+5)*3))"), "expected 22")
print(calculate_paren("2*(1-3)"), "expected -4")