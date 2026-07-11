import sys


def tokenize(s):
    tokens = []
    i = 0
    while i < len(s):
        c = s[i]
        if c.isspace():
            i += 1
            continue
        if c in "+-*/()":
            tokens.append(c)
            i += 1
            continue
        if c.isdigit() or c == ".":
            j = i
            seen_dot = False
            while j < len(s) and (s[j].isdigit() or s[j] == "."):
                if s[j] == ".":
                    if seen_dot:
                        raise ValueError("invalid number")
                    seen_dot = True
                j += 1
            num_str = s[i:j]
            if num_str == ".":
                raise ValueError("invalid number")
            tokens.append(float(num_str) if seen_dot else int(num_str))
            i = j
            continue
        raise ValueError(f"unexpected character: {c}")
    return tokens


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self):
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def parse(self):
        result = self.expr()
        if self.pos != len(self.tokens):
            raise ValueError("unexpected trailing input")
        return result

    def expr(self):
        value = self.term()
        while self.peek() in ("+", "-"):
            op = self.consume()
            rhs = self.term()
            value = value + rhs if op == "+" else value - rhs
        return value

    def term(self):
        value = self.factor()
        while self.peek() in ("*", "/"):
            op = self.consume()
            rhs = self.factor()
            if op == "*":
                value = value * rhs
            else:
                value = value / rhs
        return value

    def factor(self):
        tok = self.peek()
        if tok is None:
            raise ValueError("unexpected end of input")
        if tok == "+":
            self.consume()
            return self.factor()
        if tok == "-":
            self.consume()
            return -self.factor()
        if tok == "(":
            self.consume()
            value = self.expr()
            if self.peek() != ")":
                raise ValueError("missing closing paren")
            self.consume()
            return value
        if isinstance(tok, (int, float)):
            return self.consume()
        raise ValueError(f"unexpected token: {tok}")


def evaluate(expression):
    tokens = tokenize(expression)
    if not tokens:
        raise ValueError("empty expression")
    return Parser(tokens).parse()


def main(argv):
    if len(argv) < 2:
        print("usage: python tiny_calc.py \"<expression>\"", file=sys.stderr)
        return 2
    try:
        result = evaluate(argv[1])
    except (ValueError, ZeroDivisionError, ArithmeticError, SyntaxError):
        print("error", file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
