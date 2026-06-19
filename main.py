import time
from agents.random_agent import RandomAgent
from agents.greedy_agent import GreedyAgent
from agents.minimax_agent import MinimaxAgent
from agents.alphabeta_agent import AlphaBetaAgent
from tournament import play_game

def get_winner(score):

    black_score, white_score = score
    if black_score > white_score:
        return 1
    if white_score > black_score:
        return -1
    return 0

def run_experiment(name, my_agent_factory, opponent_agent_factory, games=20):

    wins = 0
    draws = 0
    losses = 0
    start_time = time.time()
    for i in range(games):
        if i % 2 == 0:
            score = play_game(my_agent_factory(), opponent_agent_factory())
            winner = get_winner(score)

            if winner == 1:
                wins += 1
            elif winner == 0:
                draws += 1
            else:
                losses += 1
        else:
            score = play_game(opponent_agent_factory(), my_agent_factory())
            winner = get_winner(score)

            if winner == -1:
                wins += 1
            elif winner == 0:
                draws += 1
            else:
                losses += 1

    end_time = time.time()
    total_time = end_time - start_time
    win_rate = (wins / games) * 100
    print(name)
    print("Games:", games)
    print("Wins:", wins)
    print("Draws:", draws)
    print("Losses:", losses)
    print("Win Rate:", str(round(win_rate, 2)) + "%")
    print("Time:", round(total_time, 4), "seconds")
    print("-" * 40)

run_experiment(
    "Minimax Depth 2 vs Random",
    lambda: MinimaxAgent(depth=2),
    lambda: RandomAgent(),
    20
)
run_experiment(
    "Minimax Depth 2 vs Greedy",
    lambda: MinimaxAgent(depth=2),
    lambda: GreedyAgent(),
    20
)
run_experiment(
    "Minimax Depth 3 vs Random",
    lambda: MinimaxAgent(depth=3),
    lambda: RandomAgent(),
    20
)
run_experiment(
    "Minimax Depth 3 vs Greedy",
    lambda: MinimaxAgent(depth=3),
    lambda: GreedyAgent(),
    20
)
run_experiment(
    "AlphaBeta Depth 2 vs Random",
    lambda: AlphaBetaAgent(depth=2),
    lambda: RandomAgent(),
    20
)
run_experiment(
    "AlphaBeta Depth 2 vs Greedy",
    lambda: AlphaBetaAgent(depth=2),
    lambda: GreedyAgent(),
    20
)
run_experiment(
    "AlphaBeta Depth 3 vs Random",
    lambda: AlphaBetaAgent(depth=3),
    lambda: RandomAgent(),
    20
)
run_experiment(
    "AlphaBeta Depth 3 vs Greedy",
    lambda: AlphaBetaAgent(depth=3),
    lambda: GreedyAgent(),
    20
)
run_experiment(
    "AlphaBeta Depth 4 vs Random",
    lambda: AlphaBetaAgent(depth=4),
    lambda: RandomAgent(),
    20
)
run_experiment(
    "AlphaBeta Depth 4 vs Greedy",
    lambda: AlphaBetaAgent(depth=4),
    lambda: GreedyAgent(),
    20
)