import random
from collections import defaultdict

# Exercice 1 — Jeu de base

class ShortSnake:
    """ Variante du jeu Snake """

    def __init__(self, size):
        # Q1 : stocker la taille, créer la grille
        self.size = size
        self.grid = [[0] * size for _ in range(size)]

        # Q2 : position et direction initiale du serpent
        mid = self.size // 2
        self.snake_pos = (mid, mid)
        self.snake_dir = (0, 1)
        # 1 = case occupée par le serpent (car 1 est le sercpent .. 0 = vide)
        self.grid[mid][mid] = 1

        # Q3 : position du fruit (aléatoire) et pas sur 1
        fruit_row = random.randint(0, self.size - 1)
        fruit_col = random.randint(0, self.size - 1)
        # pour ne pas tomber sur le serpent
        while (fruit_row, fruit_col) == self.snake_pos:
            fruit_row = random.randint(0, self.size - 1)
            fruit_col = random.randint(0, self.size - 1)

        self.fruit_pos = (fruit_row, fruit_col)
        # 2 = case occupée par le fruit
        self.grid[fruit_row][fruit_col] = 2

        # Q4 :
        self.score = 0

    def move(self, direction=None):
        """Q5 a Q7 : Déplace le serpent dans la direction donnée (ou None pour continuer)."""
        reward = 0

        # Q5 : Déterminer la nouvelle direction
        if direction is None:
            direction = self.snake_dir

        # Interdire le demi-tour
        opposite = (-self.snake_dir[0], -self.snake_dir[1])
        if direction == opposite:
            direction = self.snake_dir  # on ignore et on continue tout droit

        # Mettre à jour la direction courante
        self.snake_dir = direction

        # Calculer la nouvelle position
        new_row = self.snake_pos[0] + self.snake_dir[0]
        new_col = self.snake_pos[1] + self.snake_dir[1]

        # Q6 : gestion des bords
        if new_row < 0 or new_row >= self.size or new_col < 0 or new_col >= self.size:
            new_row = new_row % self.size
            new_col = new_col % self.size
            reward += -10
            self.score += -10

        # Q7 : gestion du fruit
        if (new_row, new_col) == self.fruit_pos:
            reward += 10
            self.score += 10

            self.grid[self.fruit_pos[0]][self.fruit_pos[1]] = 0

            new_fruit_row = random.randint(0, self.size - 1)
            new_fruit_col = random.randint(0, self.size - 1)
            while (new_fruit_row, new_fruit_col) == (new_row, new_col):
                new_fruit_row = random.randint(0, self.size - 1)
                new_fruit_col = random.randint(0, self.size - 1)
            self.fruit_pos = (new_fruit_row, new_fruit_col)
            self.grid[new_fruit_row][new_fruit_col] = 2

        # Mettre à jour la grille et la position
        self.grid[self.snake_pos[0]][self.snake_pos[1]] = 0
        self.snake_pos = (new_row, new_col)
        self.grid[new_row][new_col] = 1

        return reward

    def __str__(self):
        """Q8 : Affiche la grille de jeu et le score."""
        symbols = ".SF"
        rows = ["".join(symbols[cell] for cell in row) for row in self.grid]
        return "\n".join(rows) + f"\nScore: {self.score}"

    # --- Exercice 3, Q1-Q2 ---

    def save_state(self):
        """Renvoie un tuple représentant l'état actuel du jeu."""
        # TODO
        pass

    def restore_state(self, state):
        """Restaure un état précédemment sauvegardé."""
        # TODO
        pass


# Exercice 3 — Q-Learning

class GreedyPlayer:
    """Agent epsilon-greedy avec Q-Learning pour jouer au ShortSnake."""

    def __init__(self, game, epsilon=0.1, alpha=0.1, gamma=0.5):
        # Q4-Q6 : constructeur, stocker le jeu, epsilon, alpha, gamma
        # Q6 : tableau Q indexé par (état, action)
        # TODO
        pass

    def _greedy_action(self, state):
        """Q7 : Retourne l'action gloutonne pour un état donné."""
        # TODO
        pass

    def choose_action(self, state):
        """Stratégie epsilon-greedy : explore avec proba epsilon, exploite sinon."""
        # TODO
        pass

    def reward(self, state, action, reward_value, next_state):
        """Q8 : Mise à jour Q-Learning.

        Q(s,a) = (1 - alpha) * Q(s,a) + alpha * (R + gamma * max_a' Q(s', a'))
        """
        # TODO
        pass


# ============================================================
# Exercice 4 (Bonus) — Snake plus long
# ============================================================

# TODO : adapter ShortSnake pour un serpent de taille 2+


# ============================================================
# Main — Programme principal
# ============================================================

def run_game(grid_size=10, num_steps=1000, gamma=0.5, epsilon=0.1, alpha=0.1):
    """Q9-Q10 : Fait jouer l'IA et retourne l'historique des récompenses."""
    # TODO
    pass


def plot_rewards(rewards_history):
    """Q10 : Trace le graphique de l'évolution de la récompense."""
    # TODO (utiliser matplotlib)
    pass


if __name__ == "__main__":
    # Q9  : lancer une partie
    # Q10 : tracer le graphique des 1000 premières étapes
    # Q11 : relancer plusieurs fois pour lisser
    # Q12 : tester gamma = 0, 0.1, 0.5, 0.9, 1
    # Q13 : rechercher la meilleure valeur de gamma
    # Q14 : passer à 10000 étapes

    game = ShortSnake(10)
    print(game)
    print("---")
    game.move((0, 1))  # droite
    print(game)
    print("---")
    game.move((-1, 0))  # haut
    print(game)
