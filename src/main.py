#
# Copyright (C) 2026  Command_maker
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

from random import randint
from .queue import enqueue, dequeue, is_queue_empty


def clear_screen():
    print("\033c", end="")

type Board = list[list[str]]


def gen_grille_interne(n: int, m: int, b: int) -> Board:
    board: Board = [[''] * n for _ in range(m)]
    bomb_count = 0

    while bomb_count < b:
        bx = randint(0, n-1)
        by = randint(0, m-1)

        if board[bx][by] == '':
            board[bx][by] = 'B'

            directions = [(bx, by - 1), (bx, by + 1), (bx - 1, by), (bx + 1, by), (bx - 1, by - 1), (bx + 1, by - 1), (bx - 1, by + 1), (bx + 1, by + 1)]

            for dx, dy in directions:
                if 0 <= dx < n and 0 <= dy < m:
                    cell_content = board[dx][dy]

                    if cell_content == '':
                        board[dx][dy] = '1'
                    elif cell_content != 'B':
                        board[dx][dy] = str(int(cell_content) + 1)
            bomb_count += 1

    return board

def affichage_init(grille: Board) -> Board:
    return [['X'] * len(grille[0]) for _ in range(len(grille))]


def affiche_jeu(grille: Board, affichage: Board):
    n = len(grille[0])
    m = len(grille)

    print('   ', end='')
    for i in range(n):
        print(f'{i} ', end='')
    print('')
    print('   ', end='')

    for i in range(2 * n):
        print('-', end='')

    print()

    for y in range(m):
        print(f'{y} |', end='')

        for x in range(n):
            if affichage[y][x] == '':
                cell = grille[y][x] if grille[y][x] != '' else '.'
                print(f'{cell} ', end='')
            else:
                print(f'{affichage[y][x]} ', end='')

        print('|')

    print('   ', end='')

    for i in range(2 * n):
        print('-', end='')
    print()


def drapeau(affichage: Board, ligne: int, colonne: int) -> None:
    if 0 <= ligne < len(affichage) and 0 <= colonne <= len(affichage[0]):
        affichage[ligne][colonne] = 'D'


def voisins(grille: Board, affichage: Board, ligne: int, colonne: int) -> list[tuple[int, int]]:
    voisins: list[tuple[int, int]] = []
    n = len(grille[0])
    m = len(grille)

    if ligne >= 1 and affichage[ligne - 1][colonne] != '' and grille[ligne - 1][colonne] != 'B':
        enqueue(voisins, (ligne - 1, colonne))

    if ligne < n - 1 and affichage[ligne + 1][colonne] != '' and grille[ligne + 1][colonne] != 'B':
        enqueue(voisins, (ligne + 1, colonne))

    if colonne >= 1 and affichage[ligne][colonne - 1] != '' and grille[ligne][colonne - 1] != 'B':
        enqueue(voisins, (ligne, colonne - 1))

    if colonne < m - 1 and affichage[ligne][colonne + 1] != '' and grille[ligne][colonne + 1] != 'B':
        enqueue(voisins, (ligne, colonne + 1))

    return voisins


def clique(grille: Board, affichage: Board, ligne: int, colonne: int) -> bool:
    if 0 <= ligne < len(affichage) and 0 <= colonne <= len(affichage[0]) and affichage[ligne][colonne] != '':
        if grille[ligne][colonne] == 'B':
            # Le joueur a touché une bombe et a perdu
            return False
        elif grille[ligne][colonne] == '':
            # On déclenche le parcours en largeur pour dévoiler toutes les cases sans numéro
            queue: list[tuple[int, int]] = []
            enqueue(queue, (ligne, colonne))

            while not is_queue_empty(queue):
                cx, cy = dequeue(queue)

                if affichage[cx][cy] != 'D':
                    affichage[cx][cy] = ''

                    if grille[cx][cy] == '':
                        v = voisins(grille, affichage, cx, cy)

                        while not is_queue_empty(v):
                            enqueue(queue, dequeue(v))

            return True
        else:
            # Le joueur a touché un numéro, on affiche simplement la case
            affichage[ligne][colonne] = ''
            return True

    return True


grille = gen_grille_interne(8, 8, 8)
affichage = affichage_init(grille)
continuer = True

while continuer:
    clear_screen()
    # for l in grille:
    #     for c in l:
    #         c = '.' if c == '' else c
    #         print(c, end=' ')
    #     print()
    affiche_jeu(grille, affichage)

    action = input('Voulez-vous (c)liquer ou poser un (d)rapeau ? ')

    if action.lower() == 'c':
        ligne = int(input('Ligne : '))
        colonne = int(input('Colonne : '))
        continuer = clique(grille, affichage, ligne, colonne)
    elif action.lower() == 'd':
        ligne = int(input('Ligne : '))
        colonne = int(input('Colonne : '))
        drapeau(affichage, ligne, colonne)


    if not continuer:
        print('Perdu !')
