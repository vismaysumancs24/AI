# Experiment 8: Forward Chaining in First Order Logic (Definite Clauses)

def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if theta is None:
        return None
    elif x == y:
        return theta
    elif is_variable(x):
        return unify_var(x, y, theta)
    elif is_variable(y):
        return unify_var(y, x, theta)
    elif isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    else:
        return None


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    elif is_variable(x) and x in theta:
        return unify(var, theta[x], theta)
    else:
        new_theta = dict(theta)
        new_theta[var] = x
        return new_theta


def substitute(term, theta):
    if is_variable(term):
        return substitute(theta[term], theta) if term in theta else term
    if isinstance(term, tuple):
        return (term[0],) + tuple(substitute(arg, theta) for arg in term[1:])
    return term


def standardize_variables(clause, suffix):
    # clause: {"premises": [...], "conclusion": (...)}
    new_premises = []
    mapping = {}

    def std_term(term):
        if is_variable(term):
            if term not in mapping:
                mapping[term] = term + "_" + str(suffix)
            return mapping[term]
        if isinstance(term, tuple):
            return (term[0],) + tuple(std_term(a) for a in term[1:])
        return term

    for p in clause["premises"]:
        new_premises.append(std_term(p))
    new_conclusion = std_term(clause["conclusion"])
    return {"premises": new_premises, "conclusion": new_conclusion}


def forward_chaining(kb_facts, kb_rules, query):
    """
    kb_facts: list of atomic sentences, e.g. ('American','West')
    kb_rules: list of rules as dict {"premises":[...], "conclusion":(...)}
    query: atomic sentence
    """
    facts = list(kb_facts)
    rule_counter = 0

    while True:
        new = []
        for rule in kb_rules:
            rule_counter += 1
            rule_std = standardize_variables(rule, rule_counter)
            premises = rule_std["premises"]
            conclusion = rule_std["conclusion"]

            # Find all substitutions satisfying premises
            substitutions = [dict()]
            for premise in premises:
                new_substitutions = []
                for theta in substitutions:
                    for fact in facts:
                        theta2 = unify(substitute(premise, theta), fact, dict(theta))
                        if theta2 is not None:
                            new_substitutions.append(theta2)
                substitutions = new_substitutions

            for theta in substitutions:
                q_prime = substitute(conclusion, theta)
                if q_prime not in facts and q_prime not in new:
                    new.append(q_prime)
                    print("Inferred:", q_prime, "using rule", rule["premises"], "=>", rule["conclusion"])
                    if unify(q_prime, query, {}) is not None:
                        return True, facts + new

        if not new:
            return False, facts

        for f in new:
            if f not in facts:
                facts.append(f)


def main():
    # Example KB (classic criminal example simplified)
    facts = [
        ("American", "West"),
        ("Missile", "M1"),
        ("Owns", "Nono", "M1"),
        ("Enemy", "Nono", "America")
    ]

    rules = [
        {
            "premises": [("Missile", "x")],
            "conclusion": ("Weapon", "x")
        },
        {
            "premises": [("Missile", "x"), ("Owns", "Nono", "x")],
            "conclusion": ("Sells", "West", "x", "Nono")
        },
        {
            "premises": [("Enemy", "x", "America")],
            "conclusion": ("Hostile", "x")
        },
        {
            "premises": [("American", "p"), ("Weapon", "q"), ("Sells", "p", "q", "r"), ("Hostile", "r")],
            "conclusion": ("Criminal", "p")
        }
    ]

    query = ("Criminal", "West")

    print("FOL Forward Chaining")
    print("Facts:")
    for f in facts:
        print(" ", f)
    print("Query:", query)
    print()

    result, final_facts = forward_chaining(facts, rules, query)
    print("\nQuery proved?", result)
    print("Final Facts:")
    for f in final_facts:
        print(" ", f)


if __name__ == "__main__":
    main()
