# Experiment 7: Unification in First Order Logic

def is_variable(term):
    # Variables start with lowercase single letters like x, y, z or names like x1
    return isinstance(term, str) and term[0].islower()


def is_compound(term):
    return isinstance(term, tuple)


def substitute(term, subst):
    if is_variable(term):
        if term in subst:
            return substitute(subst[term], subst)
        return term
    elif is_compound(term):
        return (term[0],) + tuple(substitute(arg, subst) for arg in term[1:])
    else:
        return term


def occur_check(var, term, subst):
    term = substitute(term, subst)
    if var == term:
        return True
    elif is_compound(term):
        return any(occur_check(var, arg, subst) for arg in term[1:])
    return False


def unify_var(var, x, subst):
    if var in subst:
        return unify(subst[var], x, subst)
    elif is_variable(x) and x in subst:
        return unify(var, subst[x], subst)
    elif occur_check(var, x, subst):
        return None
    else:
        new_subst = dict(subst)
        new_subst[var] = x
        return new_subst


def unify(x, y, subst=None):
    if subst is None:
        subst = {}

    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return subst
    elif is_variable(x):
        return unify_var(x, y, subst)
    elif is_variable(y):
        return unify_var(y, x, subst)
    elif is_compound(x) and is_compound(y):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst
    else:
        return None


def main():
    # Represent predicates/functions as tuples: ('P', arg1, arg2)
    # Constants start with uppercase, variables with lowercase
    print("FOL Unification")

    expr1 = ("P", "x", ("f", "y"))
    expr2 = ("P", "a", ("f", "b"))
    print("\nExample 1:")
    print("Expr1:", expr1)
    print("Expr2:", expr2)
    print("MGU:", unify(expr1, expr2))

    expr3 = ("Knows", "John", "x")
    expr4 = ("Knows", "y", "Mary")
    print("\nExample 2:")
    print("Expr1:", expr3)
    print("Expr2:", expr4)
    print("MGU:", unify(expr3, expr4))

    expr5 = ("P", "x", "x")
    expr6 = ("P", "a", "b")
    print("\nExample 3:")
    print("Expr1:", expr5)
    print("Expr2:", expr6)
    print("MGU:", unify(expr5, expr6))

    expr7 = ("Q", "x", ("f", "x"))
    expr8 = ("Q", "y", "y")
    print("\nExample 4 (occurs check):")
    print("Expr1:", expr7)
    print("Expr2:", expr8)
    print("MGU:", unify(expr7, expr8))


if __name__ == "__main__":
    main()
