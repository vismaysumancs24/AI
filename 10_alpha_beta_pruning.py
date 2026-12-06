# Experiment 10: Alpha-Beta Pruning

import math


def alphabeta(depth, node_index, is_maximizing, values, alpha, beta, max_depth):
    # Leaf node
    if depth == max_depth:
        print(f"Leaf node value = {values[node_index]}")
        return values[node_index]

    if is_maximizing:
        best = -math.inf
        print(f"{'  ' * depth}MAX node at depth {depth}, alpha={alpha}, beta={beta}")
        for i in range(2):  # binary game tree
            value = alphabeta(depth + 1, node_index * 2 + i, False, values, alpha, beta, max_depth)
            best = max(best, value)
            alpha = max(alpha, best)
            print(f"{'  ' * depth}MAX updates: best={best}, alpha={alpha}, beta={beta}")
            if beta <= alpha:
                print(f"{'  ' * depth}Pruned remaining branches at MAX node (beta <= alpha)")
                break
        return best
    else:
        best = math.inf
        print(f"{'  ' * depth}MIN node at depth {depth}, alpha={alpha}, beta={beta}")
        for i in range(2):
            value = alphabeta(depth + 1, node_index * 2 + i, True, values, alpha, beta, max_depth)
            best = min(best, value)
            beta = min(beta, best)
            print(f"{'  ' * depth}MIN updates: best={best}, alpha={alpha}, beta={beta}")
            if beta <= alpha:
                print(f"{'  ' * depth}Pruned remaining branches at MIN node (beta <= alpha)")
                break
        return best


def minimax(depth, node_index, is_maximizing, values, max_depth):
    if depth == max_depth:
        return values[node_index]
    if is_maximizing:
        return max(
            minimax(depth + 1, node_index * 2, False, values, max_depth),
            minimax(depth + 1, node_index * 2 + 1, False, values, max_depth)
        )
    else:
        return min(
            minimax(depth + 1, node_index * 2, True, values, max_depth),
            minimax(depth + 1, node_index * 2 + 1, True, values, max_depth)
        )


def main():
    # Example game tree leaf values (left to right)
    values = [3, 5, 6, 9, 1, 2, 0, -1]
    max_depth = 3  # tree height (log2(len(values)))
    print("Alpha-Beta Pruning")
    print("Leaf values:", values)
    print()

    optimal_value = alphabeta(0, 0, True, values, -math.inf, math.inf, max_depth)
    print("\nOptimal value (Alpha-Beta):", optimal_value)

    minimax_value = minimax(0, 0, True, values, max_depth)
    print("Optimal value (Minimax):", minimax_value)
    print("Both values match:", optimal_value == minimax_value)


if __name__ == "__main__":
    main()
