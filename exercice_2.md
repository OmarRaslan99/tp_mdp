# Exercice 2 - Modélisation du MDP

## Q1 - Quelles informations constituent les états du MDP ?

Pour respecter la propriété de Markov (tout ce qui influence le futur doit être dans l'état), on a besoin de :

- **Position du serpent** `(row, col)`
- **Direction du serpent** `(dr, dc)` - car si on passe `None` à `move`, il continue tout droit
- **Position du fruit** `(fr, fc)`

Le score n'en fait pas partie : il n'influence pas l'évolution du jeu.

## Q2 - Nombre d'états pour une grille 10×10

- Position du serpent : 10 × 10 = **100**
- Direction : **4** (haut, bas, gauche, droite)
- Position du fruit : **99** (partout sauf sur le serpent)

Total = 100 × 4 × 99 = **39 600 états**

## Q3 - Et pour une grille N × M ?

$$N \times M \times 4 \times (N \times M - 1)$$

## Q4 - Quelles sont les actions du MDP ?

4 actions possibles = les 4 directions :

| Action  | Tuple    |
|---------|----------|
| Haut    | (-1, 0)  |
| Bas     | (1, 0)   |
| Gauche  | (0, -1)  |
| Droite  | (0, 1)   |

## Q5 - Les actions sont-elles différentes en fonction de l'état ?

Non, les 4 mêmes actions sont dispo dans tous les états. Par contre, si on choisit la direction opposée, le serpent l'ignore et continue tout droit - mais l'action reste "disponible", elle a juste le même effet que continuer.

## Q6 - Quelles sont les récompenses du MDP ?

3 valeurs possibles :

- **+10** : le serpent mange le fruit
- **-10** : le serpent traverse un bord
- **0** : déplacement normal (rien ne se passe)

## Q7 - Schéma du MDP (quelques états + 1 cycle)

Exemple sur une grille 3×3 (serpent mais un peu simplifié) :

```
État A                        État B                        État C
pos=(1,1) dir=droite         pos=(1,2) dir=droite          pos=(1,0) dir=droite
fruit=(0,0)                  fruit=(0,0)                   fruit=(0,0)
                                                           reward = -10 (bord)
    ── action: droite ──>        ── action: droite ──>
         reward = 0                  reward = -10

État C                        État D
pos=(1,0) dir=haut           pos=(0,0) dir=haut
fruit=(0,0)                  fruit=(?,?)
                              reward = +10 (fruit mangé!)
    ── action: haut ──>
         reward = +10

État D                        État E                        État A (CYCLE!)
pos=(0,0) dir=bas            pos=(1,0) dir=droite          pos=(1,1) dir=droite
fruit=(2,1)                  fruit=(2,1)                   fruit=(0,0)
    ── action: bas ──>           ── action: droite ──>
         reward = 0                  reward = 0
```

**Cycle** : A → B → C → (haut) → D → (bas) → E → (droite) → on peut revenir à une config similaire à A.

Le MDP est **déterministe** du point de vue des transitions (pas de proba, chaque action mène à un seul état suivant), sauf pour le placement du fruit qui est **aléatoire** quand on le mange.
