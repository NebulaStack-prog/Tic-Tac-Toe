import pygame
import sys

pygame.init()

width, height = 500, 550
size = width // 3
line_width = 4
cross_width = 12
circle_width = 10

bg = (245, 240, 250)
line = (200, 190, 220)
cross = (70, 130, 200)
circle = (230, 120, 140)
win = (100, 220, 150)
text = (60, 60, 80)

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Tic-tac-toe")

font_big = pygame.font.Font(None, 65)
font_small = pygame.font.Font(None, 40)

board = [[''] * 3 for _ in range(3)]
player = 'x'
game_over = False
winner = None
win_cells = []


def draw_board():
    screen.fill(bg)

    for i in range(1, 3):
        pygame.draw.line(screen, line, (30, i * size), (width - 30, i * size), line_width)
        pygame.draw.line(screen, line, (i * size, 30), (i * size, height - 80), line_width)

    for row in range(3):
        for col in range(3):
            x = col * size + size // 2
            y = row * size + size // 2
            is_win = (row, col) in win_cells

            if board[row][col] == 'x':
                color = win if is_win else cross
                offset = size // 4
                pygame.draw.line(screen, color, (x - offset, y - offset), (x + offset, y + offset), cross_width)
                pygame.draw.line(screen, color, (x + offset, y - offset), (x - offset, y + offset), cross_width)

            elif board[row][col] == 'o':
                color = win if is_win else circle
                pygame.draw.circle(screen, color, (x, y), size // 4, circle_width)


def check_winner():
    global winner, win_cells
    lines = [
        [(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)]
    ]

    for line in lines:
        if board[line[0][0]][line[0][1]] == board[line[1][0]][line[1][1]] == board[line[2][0]][line[2][1]] != '':
            winner = board[line[0][0]][line[0][1]]
            win_cells = line
            return True
    return False


def is_full():
    return all(board[i][j] != '' for i in range(3) for j in range(3))


def reset():
    global board, player, game_over, winner, win_cells
    board = [[''] * 3 for _ in range(3)]
    player = 'x'
    game_over = False
    winner = None
    win_cells = []


def draw_status():
    if game_over:
        if winner:
            text_display = f"{winner.upper()} Победил!"
            color = win
        else:
            text_display = "Ничья!"
            color = text
    else:
        text_display = f"Ход: {player.upper()}"
        color = cross if player == 'x' else circle

    status = font_big.render(text_display, True, color)
    screen.blit(status, (20, height - 65))

    btn = pygame.Rect(width - 170, height - 45, 150, 35)
    pygame.draw.rect(screen, (220, 210, 240), btn, border_radius=10)
    pygame.draw.rect(screen, line, btn, 2, border_radius=10)
    restart = font_small.render("Заново", True, text)
    screen.blit(restart, (width - 145, height - 40))


running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            x, y = event.pos
            if y < height - 80:
                row = y // size
                col = x // size
                if board[row][col] == '':
                    board[row][col] = player
                    if check_winner():
                        game_over = True
                    elif is_full():
                        game_over = True
                    else:
                        player = 'o' if player == 'x' else 'x'

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if width - 170 <= x <= width - 20 and height - 45 <= y <= height - 10:
                reset()

    draw_board()
    draw_status()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
