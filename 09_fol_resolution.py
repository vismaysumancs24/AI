# Experiment 9: FOL Resolution (simple implementation for CNF clauses)

def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def substitute(term, theta):
    if is_variable(term):
        if term in theta:
            return substitute(theta[term], theta)
        return term
    if isinstance(term, tuple):
        return (term[0],) + tuple(substitute(arg, theta) for arg in term[1:])
    return term


def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if theta is None:
        return None
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if is_variable(x) and x in theta:
        return unify(var, theta[x], theta)
    new_theta = dict(theta)
    new_theta[var] = x
    return new_theta


def is_negative(literal):
    return isinstance(literal, tuple) and literal[0] == "NOT"


def negate_literal(literal):
    if is_negative(literal):
        return literal[1]
    return ("NOT", literal)


def literal_atom(literal):
    return literal[1] if is_negative(literal) else literal


def standardize_clause(clause, suffix):
    mapping = {}

    def std_term(term):
        if is_variable(term):
            if term not in mapping:
                mapping[term] = term + "_" + str(suffix)
            return mapping[term]
        if isinstance(term, tuple):
            return (term[0],) + tuple(std_term(a) for a in term[1:])
        return term

    return tuple(std_term(lit) for lit in clause)


def resolve(ci, cj):
    resolvents = []
    for i, li in enumerate(ci):
        for j, lj in enumerate(cj):
            # complementary literals?
            if is_negative(li) != is_negative(lj):
                atom_i = literal_atom(li)
                atom_j = literal_atom(lj)
                theta = unify(atom_i, atom_j, {})
                if theta is not None:
                    new_clause = []
                    for k, lit in enumerate(ci):
                        if k != i:
                            new_clause.append(substitute(lit, theta))
                    for k, lit in enumerate(cj):
                        if k != j:
                            new_lit = substitute(lit, theta)
                            if new_lit not in new_clause:
                                new_clause.append(new_lit)
                    # Remove duplicates
                    unique = []
                    for lit in new_clause:
                        if lit not in unique:
                            unique.append(lit)
                    resolvents.append(tuple(unique))
    return resolvents


def resolution(kb_clauses, query):
    # Prove query by contradiction: KB U {NOT query}
    clauses = list(kb_clauses)
    # query is a single literal; add its negation as clause
    clauses.append((negate_literal(query),))

    print("Initial clauses:")
    for c in clauses:
        print(" ", c)
    print()

    new = set()
    step = 0
    for idx in range(len(clauses)):
        clauses[idx] = standardize_clause(clauses[idx], idx + 1)

    while True:
        n = len(clauses)
        for i in range(n):
            for j in range(i + 1, n):
                resolvents = resolve(clauses[i], clauses[j])
                for resolvent in resolvents:
                    step += 1
                    print(f"Resolving {clauses[i]} and {clauses[j]} -> {resolvent}")
                    if len(resolvent) == 0:
                        print("\nEmpty clause derived!")
                        return True
                    if resolvent not in clauses and resolvent not in new:
                        new.add(resolvent)
        if new.issubset(set(clauses)):
            return False
        for c in new:
            if c not in clauses:
                clauses.append(standardize_clause(c, len(clauses) + 100))
        # prevent infinite loop in simple demo
        if step > 200:
            print("Stopped: too many resolution steps.")
            return False


def main():
    # CNF clauses for classic criminal example
    # American(x) & Weapon(y) & Sells(x,y,z) & Hostile(z) => Criminal(x)
    kb = [
        (("NOT", ("American", "x")), ("NOT", ("Weapon", "y")), ("NOT", ("Sells", "x", "y", "z")), ("NOT", ("Hostile", "z")), ("Criminal", "x")),
        (("NOT", ("Missile", "x")), ("Weapon", "x")),
        (("NOT", ("Missile", "x")), ("NOT", ("Owns", "Nono", "x")), ("Sells", "West", "x", "Nono")),
        (("NOT", ("Enemy", "x", "America")), ("Hostile", "x")),
        (("American", "West"),),
        (("Missile", "M1"),),
        (("Owns", "Nono", "M1"),),
        (("Enemy", "Nono", "America"),)
    ]

    query = ("Criminal", "West")

    print("FOL Resolution Proof")
    print("Query:", query)
    print()

    result = resolution(kb, query)
    print("\nQuery proved by resolution?", result)


if __name__ == "__main__":
    main()
