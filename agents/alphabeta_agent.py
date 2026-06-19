# TODO: STUDENT IMPLEMENTATION

class AlphaBetaAgent:

    def __init__(self, depth=4):
        
        self.depth = depth

    def evaluate(self, game, player):

        opponent = -player
        black_score, white_score = game.score()
        if player == 1:
            my_pieces = black_score
            opponent_pieces = white_score
        else:
            my_pieces = white_score
            opponent_pieces = black_score
        if game.game_over():
            if my_pieces > opponent_pieces:
                return 100000
            if my_pieces < opponent_pieces:
                return -100000
            return 0

        piece_score = my_pieces - opponent_pieces
        my_moves = len(game.get_valid_moves(player))
        opponent_moves = len(game.get_valid_moves(opponent))
        mobility_score = my_moves - opponent_moves
        n = game.size
        corners = [
            (0, 0),
            (0, n - 1),
            (n - 1, 0),
            (n - 1, n - 1)
        ]

        corner_score = 0
        for r, c in corners:
            if game.board[r][c] == player:
                corner_score += 1
            elif game.board[r][c] == opponent:
                corner_score -= 1

        edge_score = 0
        for i in range(n):
            edge_positions = [
                (0, i),
                (n - 1, i),
                (i, 0),
                (i, n - 1)
            ]
            for r, c in edge_positions:
                if game.board[r][c] == player:
                    edge_score += 1
                elif game.board[r][c] == opponent:
                    edge_score -= 1

        danger_score = 0
        corner_neighbors = {
            (0, 0): [(0, 1), (1, 0), (1, 1)],
            (0, n - 1): [(0, n - 2), (1, n - 1), (1, n - 2)],
            (n - 1, 0): [(n - 2, 0), (n - 1, 1), (n - 2, 1)],
            (n - 1, n - 1): [(n - 2, n - 1), (n - 1, n - 2), (n - 2, n - 2)]
        }

        for corner, neighbors in corner_neighbors.items():
            cr, cc = corner
            if game.board[cr][cc] == 0:
                for r, c in neighbors:
                    if game.inside(r, c):
                        if game.board[r][c] == player:
                            danger_score -= 1
                        elif game.board[r][c] == opponent:
                            danger_score += 1

        return (
            10 * piece_score +
            40 * mobility_score +
            120 * corner_score +
            15 * edge_score +
            30 * danger_score
        )

    def alphabeta(self, game, depth, alpha, beta, maximizing, root_player):

        if depth == 0 or game.game_over():
            return self.evaluate(game, root_player), None
        current_player = root_player if maximizing else -root_player
        moves = game.get_valid_moves(current_player)
        if not moves:
            value, move = self.alphabeta(game, depth - 1, alpha, beta, not maximizing, root_player)
            return value, None

        if maximizing:
            best_value = float('-inf')
            best_move = None
            for move in moves:
                new_game = game.copy()
                new_game.make_move(current_player, *move)
                value, _ = self.alphabeta(new_game, depth - 1, alpha, beta, False, root_player)
                if value > best_value:
                    best_value = value
                    best_move = move
                alpha = max(alpha, best_value)
                if beta <= alpha:
                    break
            return best_value, best_move

        best_value = float('inf')
        best_move = None
        for move in moves:
            new_game = game.copy()
            new_game.make_move(current_player, *move)
            value, _ = self.alphabeta(new_game, depth - 1, alpha, beta, True, root_player)
            if value < best_value:
                best_value = value
                best_move = move
            beta = min(beta, best_value)
            if beta <= alpha:
                break
        return best_value, best_move

    def choose_move(self, game, player):

        value, move = self.alphabeta(
            game, self.depth, float('-inf'), float('inf'), True, player
        )
        return move