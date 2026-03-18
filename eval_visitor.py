from gVisitor import gVisitor

class EvalVisitor(gVisitor):
    def __init__(self):
        super().__init__()
        self.vars = {}
        self.funcs = {}

    def visitProg(self, ctx):
        for line in ctx.line():
            try:
                result = self.visit(line)
                if result is not None:
                    print(self.format_result(result))
            except Exception as e:
                print(f"Error: {e}")
        return None
    
    def visitAssignLine(self, ctx):
        if (ctx.assignment()):
            return self.visit(ctx.assignment())
        return None

    def visitExprAssignment(self, ctx):
        if ctx.expr():
            var_name = ctx.ID().getText()
            self.vars[var_name] = self.visit(ctx.expr())
        return None

    def visitFunctionAssignment(self, ctx):
        if ctx.function():
            var_name = ctx.ID().getText()
            self.funcs[var_name] = self.visit(ctx.function())
        return None

    def visitExprLine(self, ctx):
        if ctx.expr():
            return self.visit(ctx.expr())
        return None

    def visitExpr(self, ctx):
        # expr binOp expr
        if ctx.expr(0) and ctx.expr(1):
            left = self.visit(ctx.expr(0))
            right = self.visit(ctx.expr(1))
            op = ctx.binOp().getText()
            return self.evaluateBinaryOp(left, right, op)
        # listLiteral
        elif ctx.listLiteral():
            return self.visit(ctx.listLiteral())
        # funciton expr
        elif ctx.function():
            func = self.visit(ctx.function())
            arg = self.visit(ctx.expr(0))
            return func(arg)
        # ID
        elif ctx.ID():
            var_name = ctx.ID().getText()
            return self.vars.get(var_name, None)
        # '(' expr ')'
        elif ctx.expr(0):
            return self.visit(ctx.expr(0))
        return None

    def visitFunction(self, ctx):
        # listLiteral binOp ']'
        if ctx.listLiteral() and ctx.binOp():
            left = self.visit(ctx.listLiteral())
            op = ctx.binOp().getText()
            return lambda x: self.evaluateBinaryOp(left, x, op)
        # ID binOp ']'
        elif ctx.ID() and ctx.binOp() and ctx.getText().endswith(']'):
            var_name = ctx.ID().getText()
            op = ctx.binOp().getText()
            return lambda x: self.evaluateBinaryOp(self.vars.get(var_name, []), x, op)
        # listLiteral
        elif ctx.listLiteral():
            return lambda x: self.visit(ctx.listLiteral())
        # function '@:' function
        elif ctx.function(0) and ctx.function(1):
            func1 = self.visit(ctx.function(0))
            func2 = self.visit(ctx.function(1))
            return lambda x: func1(func2(x))
        # ']'
        elif ctx.getText() == ']':
            return lambda x: x
        # '#'
        elif ctx.getText() == '#':
            return lambda x: [len(x)] if isinstance(x, list) else None
        # 'i.'
        elif ctx.getText() == 'i.':
            return lambda x: list(range(x[0])) if isinstance(x, list) and len(x) == 1 else None
        # binOp (':' | '/')
        elif ctx.binOp():
            op = ctx.binOp().getText()
            if ctx.getText().endswith(':'):
                return lambda x: self.evaluateBinaryOp(x, x, op)
            elif ctx.getText().endswith('/'):
                return lambda x: self.fold(op, x)
        # ID
        elif ctx.ID():
            func_name = ctx.ID().getText()
            return self.funcs.get(func_name, None)
        return None

    def visitListLiteral(self, ctx):
        return [int(s.getText().replace('_', '-')) for s in ctx.SCALAR()]

    def evaluateBinaryOp(self, left, right, op):
        if op.endswith('~'):
            left, right = right, left
            op = op[:-1]
        # admit different sizes
        if op == ',':
            return left + right
        elif op == '#':
            if isinstance(left, list) and isinstance(right, list):
                return [r for l, r in zip(left, right) if l != 0]
            return None
        elif op == '{':
            return [right[i] for i in left if 0 <= i < len(right)] if isinstance(left, list) and isinstance(right, list) else None
        
        # admit (n op n) or (1 op n) or (n op 1)
        if len(left) == 1:
            left = left * len(right)
        elif len(right) == 1:
            right = right * len(left)
        elif len(left) != len(right):
            raise ValueError("length error")
        
        if op == '+':
            return [l + r for l, r in zip(left, right)]
        elif op == '-':
            return [l - r for l, r in zip(left, right)]
        elif op == '*':
            return [l * r for l, r in zip(left, right)]
        elif op == '%':
            return [l // r for l, r in zip(left, right)]
        elif op == '|':
            return [r % l for l, r in zip(left, right)]
        elif op == '^':
            return [l ** r for l, r in zip(left, right)]
        elif op == '>':
            return [1 if l > r else 0 for l, r in zip(left, right)]
        elif op == '<':
            return [1 if l < r else 0 for l, r in zip(left, right)]
        elif op == '>=':
            return [1 if l >= r else 0 for l, r in zip(left, right)]
        elif op == '<=':
            return [1 if l <= r else 0 for l, r in zip(left, right)]
        elif op == '=':
            return [1 if l == r else 0 for l, r in zip(left, right)]
        elif op == '<>':
            return [1 if l != r else 0 for l, r in zip(left, right)]
        return None

    # auxiliar functions
    def format_result(self, res):
        if isinstance(res, list):
            return ' '.join(str(x).replace('-', '_') if x < 0 else str(x) for x in res)
        # scalar
        val = str(res)
        return val.replace('-', '_') if res < 0 else val
    
    def fold(self, op, lst):
        if not lst:
            return None
        result = [lst[0]]
        for item in lst[1:]:
            result = self.evaluateBinaryOp(result, [item], op)
        return result