import random
from collections import defaultdict, deque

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

    # Exercice 3, Q1-Q2

    def save_state(self):
        """Renvoie un tuple représentant l'état actuel du jeu."""
        return (self.snake_pos, self.snake_dir, self.fruit_pos)

    def restore_state(self, state):
        """Restaure un état précédemment sauvegardé."""
        snake_pos, snake_dir, fruit_pos = state

        # Effacer l'ancienne position du serpent et du fruit
        self.grid[self.snake_pos[0]][self.snake_pos[1]] = 0
        self.grid[self.fruit_pos[0]][self.fruit_pos[1]] = 0

        # Restaurer les attributs
        self.snake_pos = snake_pos
        self.snake_dir = snake_dir
        self.fruit_pos = fruit_pos

        # Metre à jour la grille
        self.grid[snake_pos[0]][snake_pos[1]] = 1
        self.grid[fruit_pos[0]][fruit_pos[1]] = 2


# Exercice 3 — Q-Learning

class GreedyPlayer:
    """Agent epsilon-greedy avec Q-Learning """

    # Les 4 actions possibles (haut, bas, gauche, droite)
    ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def __init__(self, game, epsilon=0.1, alpha=0.1, gamma=0.5):
        # Q5 : stocker l'instance du jeu
        self.game = game
        # Q4 : paramètres epsilon-greedy et Q-Learning
        self.epsilon = epsilon
        self.alpha = alpha
        self.gamma = gamma
        # Q6 : tableau Q indexé par (état, action), valeurs initiales à 0
        self.action_values = defaultdict(float)

    def _greedy_action(self, state):
        """Q7 : Retourne l'action gloutonne pour un état donné"""
        best_value = max(self.action_values[(state, a)] for a in self.ACTIONS)
        best_actions = [a for a in self.ACTIONS
                        if self.action_values[(state, a)] == best_value]
        return random.choice(best_actions)

    def choose_action(self, state):
        """Stratégie epsilon-greedy : explore avec proba epsilon, exploite sinon."""
        if random.random() < self.epsilon:
            return random.choice(self.ACTIONS)
        return self._greedy_action(state)

    def reward(self, state, action, reward_value, next_state):
        """Q8 : Mise à jour Q-Learning.

        Q(s,a) = (1 - alpha) * Q(s,a) + alpha * (R + gamma * max_a' Q(s', a'))
        """
        best_next = max(self.action_values[(next_state, a)] for a in self.ACTIONS)
        self.action_values[(state, action)] = (
            (1 - self.alpha) * self.action_values[(state, action)]
            + self.alpha * (reward_value + self.gamma * best_next)
        )

# Exercice 4 (Bonus) — Snake plus long

class LongSnake:
    """Snake de taille variable (>= 1). Généralise ShortSnake."""

    def __init__(self, size, snake_length=2):
        self.size = size
        self.snake_length = snake_length
        self.grid = [[0] * size for _ in range(size)]

        # Corps du serpent : deque de positions, tête en premier
        mid = size // 2
        self.snake_body = deque()
        for i in range(snake_length):
            pos = (mid, mid - i)
            self.snake_body.append(pos)
            self.grid[pos[0]][pos[1]] = 1

        self.snake_dir = (0, 1)  # direction initiale : droite

        # Fruit
        self.fruit_pos = None
        self._place_fruit()

        self.score = 0

    def _place_fruit(self):
        """Place un fruit aléatoirement, pas sur le serpent."""
        while True:
            fr = random.randint(0, self.size - 1)
            fc = random.randint(0, self.size - 1)
            if (fr, fc) not in self.snake_body:
                self.fruit_pos = (fr, fc)
                self.grid[fr][fc] = 2
                break

    def move(self, direction=None):
        """Déplace le serpent. Mêmes règles que ShortSnake + auto-intersection."""
        reward = 0

        if direction is None:
            direction = self.snake_dir

        # Interdire le demi-tour
        opposite = (-self.snake_dir[0], -self.snake_dir[1])
        if direction == opposite:
            direction = self.snake_dir

        self.snake_dir = direction

        # Nouvelle position de la tête
        head = self.snake_body[0]
        new_row = head[0] + self.snake_dir[0]
        new_col = head[1] + self.snake_dir[1]

        # Gestion des bords
        if new_row < 0 or new_row >= self.size or new_col < 0 or new_col >= self.size:
            new_row = new_row % self.size
            new_col = new_col % self.size
            reward += -10
            self.score += -10

        new_head = (new_row, new_col)

        # Auto-intersection : vérifier contre le corps sauf la queue
        # (la queue va bouger, donc elle libère sa case)
        body_without_tail = list(self.snake_body)[:-1]
        if new_head in body_without_tail:
            reward += -10
            self.score += -10

        # Gestion du fruit
        ate_fruit = False
        if new_head == self.fruit_pos:
            reward += 10
            self.score += 10
            self.grid[self.fruit_pos[0]][self.fruit_pos[1]] = 0
            ate_fruit = True

        # Retirer la queue de la grille
        tail = self.snake_body.pop()
        self.grid[tail[0]][tail[1]] = 0

        # Ajouter la nouvelle tête
        self.snake_body.appendleft(new_head)
        self.grid[new_row][new_col] = 1

        # Placer un nouveau fruit si mangé
        if ate_fruit:
            self._place_fruit()

        return reward

    def save_state(self):
        """Renvoie un tuple représentant l'état actuel du jeu."""
        return (tuple(self.snake_body), self.snake_dir, self.fruit_pos)

    def restore_state(self, state):
        """Restaure un état précédemment sauvegardé."""
        body_tuple, snake_dir, fruit_pos = state

        # Effacer les anciennes positions
        for pos in self.snake_body:
            self.grid[pos[0]][pos[1]] = 0
        self.grid[self.fruit_pos[0]][self.fruit_pos[1]] = 0

        # Restaurer
        self.snake_body = deque(body_tuple)
        self.snake_dir = snake_dir
        self.fruit_pos = fruit_pos

        # Mettre à jour la grille
        for pos in self.snake_body:
            self.grid[pos[0]][pos[1]] = 1
        self.grid[fruit_pos[0]][fruit_pos[1]] = 2

    def __str__(self):
        symbols = ".SF"
        rows = ["".join(symbols[cell] for cell in row) for row in self.grid]
        return "\n".join(rows) + f"\nScore: {self.score}"

# Main — Programme principal

def run_game(grid_size=10, num_steps=1000, gamma=0.5, epsilon=0.1, alpha=0.1,
             snake_length=1):
    """Q9 : Faire jouer l'IA et retourne l'historique des récompenses."""
    if snake_length <= 1:
        game = ShortSnake(grid_size)
    else:
        game = LongSnake(grid_size, snake_length=snake_length)
    player = GreedyPlayer(game, epsilon=epsilon, alpha=alpha, gamma=gamma)

    rewards_history = []

    for _ in range(num_steps):
        # 1. Observer l'état courant
        state = game.save_state()
        # 2. Choisir une action
        action = player.choose_action(state)
        # 3. Exécuter l'action
        reward_value = game.move(action)
        # 4. Observer le nouvel état
        next_state = game.save_state()
        # 5. Mettre à jour Q
        player.reward(state, action, reward_value, next_state)
        # 6. Enregistrer la récompense
        rewards_history.append(reward_value)

    return rewards_history


def plot_rewards(rewards_history, title="Évolution de la récompense cumulée"):
    """Q10 : Trace le graphique de l'évolution de la récompense cumulée."""
    import matplotlib.pyplot as plt
    import numpy as np

    cumulative = np.cumsum(rewards_history)
    plt.figure()
    plt.plot(cumulative)
    plt.xlabel("Étape")
    plt.ylabel("Récompense cumulée")
    plt.title(title)
    plt.grid(True)
    plt.show()


def plot_rewards_averaged(num_runs=50, num_steps=1000, gamma=0.5, epsilon=0.1, alpha=0.1,
                          title=None):
    """Q11 : Lance plusieurs parties et trace la récompense cumulée moyenne."""
    import matplotlib.pyplot as plt
    import numpy as np

    all_rewards = np.zeros(num_steps)
    for _ in range(num_runs):
        rewards = run_game(num_steps=num_steps, gamma=gamma, epsilon=epsilon, alpha=alpha)
        all_rewards += np.cumsum(rewards)
    all_rewards /= num_runs

    if title is None:
        title = f"Récompense cumulée moyenne ({num_runs} runs, γ={gamma})"

    plt.figure()
    plt.plot(all_rewards)
    plt.xlabel("Étape")
    plt.ylabel("Récompense cumulée moyenne")
    plt.title(title)
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    import matplotlib.pyplot as plt
    import numpy as np

    # # Q9-Q10 : lancer une partie et tracer le graphique
    # rewards = run_game(grid_size=10, num_steps=1000, gamma=0.5, epsilon=0.1, alpha=0.1)
    # print(f"Score total : {sum(rewards)}")
    # print(f"Récompense moyenne : {sum(rewards) / len(rewards):.2f}")
    # plot_rewards(rewards)

    # # Q11 : lisser en moyenne sur 50 parties
    # plot_rewards_averaged(num_runs=50, num_steps=1000, gamma=0.5)

    # # Q12 : comparer gamma = 0, 0.1, 0.5, 0.9, 1 sur un même graphique
    # gammas = [0, 0.1, 0.5, 0.9, 1]
    # num_runs = 50
    # num_steps = 1000
    #
    # plt.figure()
    # for g in gammas:
    #     all_rewards = np.zeros(num_steps)
    #     for _ in range(num_runs):
    #         r = run_game(num_steps=num_steps, gamma=g)
    #         all_rewards += np.cumsum(r)
    #     all_rewards /= num_runs
    #     plt.plot(all_rewards, label=f"γ={g}")
    #
    # plt.xlabel("Étape")
    # plt.ylabel("Récompense cumulée moyenne")
    # plt.title(f"Comparaison des valeurs de γ ({num_runs} runs)")
    # plt.legend()
    # plt.grid(True)
    # plt.show()

    # # Q13 : recherche plus fine de la meilleure valeur de gamma
    # gammas_fine = [i / 10 for i in range(11)]  # 0.0, 0.1, ..., 1.0
    # num_runs = 50
    # num_steps = 1000
    # best_gamma = None
    # best_score = float('-inf')
    #
    # print("\n--- Q13 : Recherche du meilleur γ ---")
    # for g in gammas_fine:
    #     total = 0
    #     for _ in range(num_runs):
    #         r = run_game(num_steps=num_steps, gamma=g)
    #         total += sum(r)
    #     avg_score = total / num_runs
    #     print(f"  γ={g:.1f} → score moyen = {avg_score:.1f}")
    #     if avg_score > best_score:
    #         best_score = avg_score
    #         best_gamma = g
    #
    # print(f"  Meilleur γ = {best_gamma} (score moyen = {best_score:.1f})")

    # # Q14 : passer à 10000 étapes
    # num_steps_long = 10000
    # best_gamma_long = None
    # best_score_long = float('-inf')
    #
    # print(f"\n--- Q14 : Recherche du meilleur γ avec {num_steps_long} étapes ---")
    # plt.figure()
    # for g in gammas_fine:
    #     total = 0
    #     all_rewards = np.zeros(num_steps_long)
    #     for _ in range(num_runs):
    #         r = run_game(num_steps=num_steps_long, gamma=g)
    #         total += sum(r)
    #         all_rewards += np.cumsum(r)
    #     all_rewards /= num_runs
    #     avg_score = total / num_runs
    #     print(f"  γ={g:.1f} → score moyen = {avg_score:.1f}")
    #     plt.plot(all_rewards, label=f"γ={g}")
    #     if avg_score > best_score_long:
    #         best_score_long = avg_score
    #         best_gamma_long = g
    #
    # print(f"  Meilleur γ = {best_gamma_long} (score moyen = {best_score_long:.1f})")
    #
    # plt.xlabel("Étape")
    # plt.ylabel("Récompense cumulée moyenne")
    # plt.title(f"Comparaison des γ — {num_steps_long} étapes ({num_runs} runs)")
    # plt.legend()
    # plt.grid(True)
    # plt.show()

    # # ============================================================
    # # Exercice 4 (Bonus) — Snake plus long
    # # ============================================================

    # # Q5-Q6 : comparer serpent taille 1 vs taille 2 sur un même graphique
    # num_runs = 50
    # num_steps = 1000
    # best_g = best_gamma  # utiliser le meilleur gamma trouvé en Q13
    #
    # plt.figure()
    # for length in [1, 2]:
    #     all_rewards = np.zeros(num_steps)
    #     for _ in range(num_runs):
    #         r = run_game(num_steps=num_steps, gamma=best_g, snake_length=length)
    #         all_rewards += np.cumsum(r)
    #     all_rewards /= num_runs
    #     plt.plot(all_rewards, label=f"Taille {length}")
    #
    # plt.xlabel("Étape")
    # plt.ylabel("Récompense cumulée moyenne")
    # plt.title(f"Comparaison serpent taille 1 vs 2 (γ={best_g}, {num_runs} runs)")
    # plt.legend()
    # plt.grid(True)
    # plt.show()

    # # Q7 : augmenter la taille du serpent tant que praticable
    # num_steps = 5000
    # snake_lengths = [1, 2, 3, 4, 5]
    #
    # plt.figure()
    # for length in snake_lengths:
    #     all_rewards = np.zeros(num_steps)
    #     for _ in range(num_runs):
    #         r = run_game(num_steps=num_steps, gamma=best_g, snake_length=length)
    #         all_rewards += np.cumsum(r)
    #     all_rewards /= num_runs
    #     plt.plot(all_rewards, label=f"Taille {length}")
    #     print(f"  Serpent taille {length} → score moyen = {all_rewards[-1]:.1f}")
    #
    # plt.xlabel("Étape")
    # plt.ylabel("Récompense cumulée moyenne")
    # plt.title(f"Comparaison par taille de serpent (γ={best_g}, {num_runs} runs, {num_steps} étapes)")
    # plt.legend()
    # plt.grid(True)
    # plt.show()

    # Graphique style "récompense moyenne lissée" (comme dans l'image du cours)
    gammas_plot = [0, 0.1, 0.5, 0.9, 1.0]
    num_runs_plot = 50
    num_steps_plot = 50000
    window = 500  # taille de la fenêtre de lissage

    plt.figure()
    for g in gammas_plot:
        all_rewards = np.zeros(num_steps_plot)
        for _ in range(num_runs_plot):
            r = run_game(num_steps=num_steps_plot, gamma=g)
            all_rewards += np.array(r)
        all_rewards /= num_runs_plot
        smoothed = np.convolve(all_rewards, np.ones(window) / window, mode='valid')
        plt.plot(smoothed, label=f"gamma = {g}")

    plt.xlabel("Étapes")
    plt.ylabel("Récompense moyenne (lissée)")
    plt.title("Évolution des récompenses (Q-Learning)")
    plt.legend()
    plt.grid(True)
    plt.show()
