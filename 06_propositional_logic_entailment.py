# Experiment 6: Propositional Logic Entailment using Truth Table

def implies(p, q):
    return (not p) or q


def iff(p, q):
    return p == q


def evaluate(expression, model):
    # expression is a function taking model dict
    return expression(model)


def tt_check_all(kb, query, symbols, model):
    if not symbols:
        if evaluate(kb, model):
            return evaluate(query, model)
        else:
            return True  # KB false in this model, so it doesn't contradict entailment
    else:
        rest = symbols[1:]
        first = symbols[0]

        model_true = dict(model)
        model_true[first] = True

        model_false = dict(model)
        model_false[first] = False

        return tt_check_all(kb, query, rest, model_true) and \
               tt_check_all(kb, query, rest, model_false)


def tt_entails(kb, query, symbols):
    return tt_check_all(kb, query, symbols, {})


def main():
    # Example Knowledge Base:
    # 1. P => Q
    # 2. Q => R
    # Query: P => R
    symbols = ["P", "Q", "R"]

    def kb(model):
        return implies(model["P"], model["Q"]) and implies(model["Q"], model["R"])

    def query(model):
        return implies(model["P"], model["R"])

    print("Propositional Logic Entailment (Truth Table Method)")
    print("Knowledge Base:")
    print("1. P => Q")
    print("2. Q => R")
    print("Query: P => R")

    result = tt_entails(kb, query, symbols)
    print("\nDoes KB entail Query?", result)

    # Another example
    print("\n--- Another Example ---")

    def kb2(model):
        return model["P"] and implies(model["P"], model["Q"])

    def query2(model):
        return model["Q"]

    def query3(model):
        return model["R"]

    print("KB: P, P => Q")
    print("Query1: Q ->", tt_entails(kb2, query2, ["P", "Q", "R"]))
    print("Query2: R ->", tt_entails(kb2, query3, ["P", "Q", "R"]))


if __name__ == "__main__":
    main()
