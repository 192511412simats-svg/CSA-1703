def minimax(depth, node, maximizing):

    if depth == 2:
        return node

    if maximizing:
        return max(minimax(depth + 1, node + i, False)
                   for i in [1, 2])

    else:
        return min(minimax(depth + 1, node + i, True)
                   for i in [1, 2])


print("Best value:", minimax(0, 0, True))
