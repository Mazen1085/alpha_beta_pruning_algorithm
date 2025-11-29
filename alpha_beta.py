# --- Step 1: Define utility functions ---

def get_children(node, game_tree):
    """Return the children of a given node."""
    return game_tree.get(node, [])

def evaluate(node):
    """Return the evaluation value of a leaf node."""
    if isinstance(node, (int, float)):
        return node
    return 0  # Non-Leaf nodes return 0 if not explicitly handled

# --- Step 2: Alpha-Beta recursive function ---

def alpha_beta(node, depth, alpha, beta, maximizing_player, game_tree):
    """  
    Perform the Alpha-Beta Pruning search.
    """  
    # Base case: reached Leaf node or depth limit  
    children = get_children(node, game_tree)  
    if depth == 0 or not children:  
        return evaluate(node)  

    # Maximizing player's turn  
    if maximizing_player:  
        return max_value(node, depth, alpha, beta, game_tree)  
    else:  
        return min_value(node, depth, alpha, beta, game_tree)

# --- Step 3: Handle Maximizer and Minimizer separately ---

def max_value(node, depth, alpha, beta, game_tree):
    """Maximizing player's turn."""
    value = float('-inf')
    for child in get_children(node, game_tree):
        value = max(value, alpha_beta(child, depth - 1, alpha, beta, False, game_tree))
        alpha = max(alpha, value)
        if alpha >= beta:
            # Pruning occurs
            break
    return value

def min_value(node, depth, alpha, beta, game_tree):
    """Minimizing player's turn."""
    value = float('inf')
    for child in get_children(node, game_tree):
        value = min(value, alpha_beta(child, depth - 1, alpha, beta, True, game_tree))
        beta = min(beta, value)
        if beta <= alpha:
            # Pruning occurs
            break
    return value

# --- Step 4: Run the algorithm with a sample tree ---

if __name__ == "__main__":
    # Define a sample game tree
    game_tree = {
        'A': ['B', 'C'], 
        'B': ['D', 'E'], 
        'C': ['F', 'G'], 
        'D': [10, 9], 
        'E': [14, 18], 
        'F': [5, 4], 
        'G': [50, 3]
    }

    # Run Alpha-Beta Pruning
    best_value = alpha_beta('A', 3, float('-inf'), float('inf'), True, game_tree)
    print("✔ Best value for MAX:", best_value)