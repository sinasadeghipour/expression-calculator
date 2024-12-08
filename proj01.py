import math

PI = 3.14159
EN = 2.71828


class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        raise IndexError("pop from empty stack")

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        raise IndexError("peek from empty stack")

    def is_empty(self):
        return len(self.stack) == 0


class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.queue.pop(0)

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0


class OperatorPrecedence:
    @staticmethod
    def get_precedence(op):
        if op == '+' or op == '-':
            return 1
        if op == '*' or op == '/':
            return 2
        if op == '^':
            return 3
        if op == '!':
            return 4
        return 0


class OperatorApplicator:
    @staticmethod
    def apply(operands, operator, expr):
        if operator == '+':
            right = operands.pop()
            left = operands.pop()
            operands.append(left + right)
        elif operator == '-':
            right = operands.pop()
            left = operands.pop()
            operands.append(left - right)
        elif operator == '*':
            right = operands.pop()
            left = operands.pop()
            operands.append(left * right)
        elif operator == '/':
            right = operands.pop()
            left = operands.pop()
            if right == 0:
                print("Arithmetic Error")
                raise ValueError("Arithmetic Error")
            else:
                operands.append(left / right)
        elif operator == '^':
            right = operands.pop()
            left = operands.pop()
            count = expr.index("^")
            if expr[count - 1] == ')':
                if left < 0 and int(right) != right:
                    print("Arithmetic Error")
                    raise ValueError("Arithmetic Error")
                elif left < 0 and int(right) == right:
                    operands.append(left ** right)
            elif left < 0:
                if right % 2 == 0:
                    operands.append(-(left ** right))
                else:
                    operands.append(left ** right)
            else:
                operands.append(left ** right)
        elif operator == '!':
            left = operands.pop()
            if left == int(left):
                count = expr.index("!")
                if expr[count - 1] == ')':
                    if left < 0:
                        print("Arithmetic Error")
                        raise ValueError("Arithmetic Error")
                    else:
                        operands.append(math.factorial(left))
                elif left < 0:
                    operands.append(-math.factorial(-left))
                else:
                    operands.append(math.factorial(left))
            else:
                print("Arithmetic Error")
                raise ValueError("Arithmetic Error")


class ParenthesisValidator:
    @staticmethod
    def validate(expression):
        stack = []
        main = []

        for char in expression:
            if char == '(' or char == ')':
                main.append(char)

        for char in main:
            if char == '(':
                stack.append(char)
            elif char == ')':
                if not stack:
                    print('Invalid Format')
                    raise ValueError('Invalid Format')

                stack.pop()
        if stack:
            print('Invalid Format')
            raise ValueError('Invalid Format')


class NumberParser:
    @staticmethod
    def parse(expression, i):
        num = 0
        sign = 1
        if expression[i] == '-':
            sign = -1
            i += 1
        while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
            if expression[i] == '.':
                i += 1
                dec_place = 0.1
                while i < len(expression) and expression[i].isdigit():
                    num += int(expression[i]) * dec_place
                    dec_place /= 10
                    i += 1
            else:
                num = num * 10 + int(expression[i])
                i += 1
        return sign * num, i


class ConstantReplacer:
    @staticmethod
    def replace(expression):
        expression = expression.replace('PI', str(PI)).replace('EN', str(EN))
        return expression


class ExpressionCalculator:
    @staticmethod
    def calculate(expression):
        ParenthesisValidator.validate(expression)
        operators = []
        operands = []
        i = 0

        while i < len(expression):
            if expression[i] == ' ':
                i += 1
                continue
            elif expression[i] == '(':
                operators.append(expression[i])
            elif expression[i] == ')':
                while operators and operators[-1] != '(':
                    OperatorApplicator.apply(operands, operators.pop(), expression)
                operators.pop()
            elif expression[i].isdigit() or (
                    expression[i] == '-' and (i == 0 or expression[i - 1] == '(' or expression[i - 1] in '+-*/^')):
                num, i = NumberParser.parse(expression, i)
                operands.append(num)
                continue
            elif expression[i:i + 2] == 'PI':
                operands.append(PI)
                i += 2
            elif expression[i:i + 2] == 'EN':
                operands.append(EN)
                i += 2
            else:
                while operators and OperatorPrecedence.get_precedence(
                        operators[-1]) >= OperatorPrecedence.get_precedence(expression[i]):
                    OperatorApplicator.apply(operands, operators.pop(), expression)
                operators.append(expression[i])
            i += 1

        while operators:
            OperatorApplicator.apply(operands, operators.pop(), expression)

        return operands[-1]


class InputValidator:
    @staticmethod
    def validate(x):
        valid_chars = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789=+-*/^().! ")
        for char in x:
            if char not in valid_chars:
                print('Invalid Input')
                raise ValueError("Invalid Input")

    @staticmethod
    def is_valid_key(key):
        if key.startswith('-'):
            print('Invalid Format')
            raise ValueError("Invalid Format")
        return len(key) == 1 and key.isalpha() or (len(key) == 2 and key[0] == '-' and key[1].isalpha())


class DependencyChecker:
    @staticmethod
    def detect_cycle(dependencies):
        visited = set()
        for key in dependencies:
            stack = set()
            if not DependencyChecker.visit(key, dependencies, visited, stack):
                return True
        return False

    @staticmethod
    def visit(key, dependencies, visited, stack):
        if key in stack:
            return False
        if key in visited:
            return True

        stack.add(key)
        if key in dependencies:
            for dep in dependencies[key]:
                if not DependencyChecker.visit(dep, dependencies, visited, stack):
                    return False
        stack.remove(key)
        visited.add(key)
        return True


class ExpressionEvaluator:
    @staticmethod
    def evaluate(expr, result_dict):
        for var in result_dict:
            if var in expr:
                expr = expr.replace(var, str(result_dict[var]))

        try:
            return ExpressionCalculator.calculate(expr)
        except:
            return expr


class MainProcessor:
    def __init__(self):
        self.result_dict = {}
        self.dependencies = {}

    def process_input(self, y):
        for _ in range(y):
            x = input().strip()
            InputValidator.validate(x)
            parts = list(x)
            count = 0
            left = []
            if '=' in x:
                for i in parts:
                    if i == '=':
                        break
                    else:
                        left.append(i)
                        count += 1

                left_var = ''.join(left).strip()
                right = ''.join(parts[count + 1:]).strip()

                if not InputValidator.is_valid_key(left_var):
                    print("Invalid Format")
                    raise ValueError("Invalid Format")

                if left_var in self.result_dict and right.replace('.', '', 1).isdigit():
                    print("Inconsistency")
                    raise ValueError("Inconsistency")

                right = ConstantReplacer.replace(right)
                self.result_dict[left_var] = right

                words = []
                i = 0
                while i < len(right):
                    if right[i] == '-' and i + 1 < len(right) and right[i + 1].isalpha():
                        words.append(right[i:i + 2])
                        i += 2
                    elif right[i].isalpha():
                        words.append(right[i])
                        i += 1
                    else:
                        i += 1
                self.dependencies[left_var] = words
            else:
                print(ExpressionCalculator.calculate(x))

        if DependencyChecker.detect_cycle(self.dependencies):
            print("Circular Dependency")
            raise ValueError("Circular Dependency")

        for left_var in self.dependencies:
            for dep in self.dependencies[left_var]:
                if dep not in self.result_dict:
                    print("Not Defined Variable")
                    raise ValueError("Not Defined Variable")

        for left_var in self.result_dict:
            result_value = ExpressionEvaluator.evaluate(self.result_dict[left_var], self.result_dict)
            if isinstance(result_value, float):
                result_value_str = str(result_value)
                if '.' in result_value_str:
                    result_value_str = result_value_str[:result_value_str.index('.') + 5]
                print(f'{left_var.upper()}={result_value_str.rstrip("0").rstrip(".")}')
            else:
                print(f'{left_var.upper()}={int(result_value)}')


try:
    y = int(input())
    processor = MainProcessor()
    processor.process_input(y)
except:
    pass
