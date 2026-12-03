"""
Infix to Postfix
핵심 아이디어: operand는 output에 넣고 operator는 stack에서 우선순위를 비교한다. Postfix는 stack으로 계산한다.
시간복잡도: 변환, 계산 O(n)
"""

class Infix2Postfix:
    def precedence(self, op):
        if op in ('+', '-'):
            return 1
        elif op in ('*', '/'):
            return 2
        elif op == '^':
            return 3
        return 0

    def is_operand(self, token):
        return token not in ('+', '-', '*', '/', '^', '(', ')')

    def tokenization(self, expression):
        tokens = []
        number = []
        for ch in expression:
            if ch in '0123456789.':
                number.append(ch)
            else:
                if number:
                    tokens.append(''.join(number))
                    number = []
                if ch != ' ':
                    tokens.append(ch)
        if number:
            tokens.append(''.join(number))
        return tokens

    def infix_to_postfix(self, expression):
        self.stack = []
        self.output = []
        expression = self.tokenization(expression)

        for token in expression:
            if self.is_operand(token):
                self.output.append(token)
            elif token == '(':
                self.stack.append(token)
            elif token == ')':
                while self.stack and self.stack[-1] != '(':
                    self.output.append(self.stack.pop())
                self.stack.pop()
            else:
                while self.stack and self.precedence(self.stack[-1]) >= self.precedence(token):
                    
                    if token == '^' and self.stack[-1] == '^':
                        break
                    self.output.append(self.stack.pop())
                self.stack.append(token)

        while self.stack:
            self.output.append(self.stack.pop())
        return ' '.join(self.output)


def evaluate_postfix(postfix):
    stack = []
    for ch in postfix.split():
        if ch not in ('+', '-', '*', '/', '^'):
            stack.append(float(ch))
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            if ch == '+':
                stack.append(op1 + op2)
            elif ch == '-':
                stack.append(op1 - op2)
            elif ch == '*':
                stack.append(op1 * op2)
            elif ch == '/':
                stack.append(op1 / op2)
            elif ch == '^':
                stack.append(op1 ** op2)
    return stack.pop()


if __name__ == '__main__':
    print(evaluate_postfix('8 2 / 3 - 3 2 * +'))
    print(evaluate_postfix('1 3 2 * -'))

    converter = Infix2Postfix()
    for expression in ['1/2+3', '1-2*3', '1+2-3', '(1+2*3)/4',
                       '(1*(2+3))/4', '(117.32+83)*49', '117.32+83*49',
                       '2^3^2', '3.5+5*(2^3-40.11)^(2+1*2.0)-8.5']:
        postfix = converter.infix_to_postfix(expression)
        print('Infix:', expression)
        print('Postfix:', postfix)
        print('Result:', evaluate_postfix(postfix))
