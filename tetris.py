import pygame
import random
import sys

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Tetris')

FPS = 60

GRID_WIDTH = 10
GRID_HEIGHT = 20
BLOCK_SIZE = 30
GRID_OFFSET_X = 50
GRID_OFFSET_Y = 50
GRID_OFFSET_Y_END = GRID_OFFSET_Y + GRID_HEIGHT * BLOCK_SIZE

NEXT_PIECE_WIDTH = 5
NEXT_PIECE_HEIGHT = 5
NEXT_PIECE_OFFSET_X = 550
NEXT_PIECE_OFFSET_Y = 50

COLORS = [
    (0, 0, 0),
    (0, 255, 255),
    (255, 255, 0),
    (128, 0, 128),
    (0, 255, 0),
    (255, 0, 0),
    (0, 0, 255),
    (255, 165, 0)
]

SHAPES = [
    [[1, 1, 1, 1]],
    [[1, 1], [1, 1]],
    [[0, 1, 0], [1, 1, 1]],
    [[0, 1, 0], [0, 1, 0], [0, 1, 0], [0, 1, 0]],
    [[0, 1, 1], [1, 1, 0]],
    [[1, 1, 0], [0, 1, 1]],
    [[1, 0, 0], [1, 1, 1]],
    [[0, 0, 1], [1, 1, 1]]
]

GRID_BORDER_COLOR = (100, 100, 100)
GRID_BORDER_WIDTH = 2
BLOCK_BORDER_COLOR = (50, 50, 50)
BLOCK_BORDER_WIDTH = 1
DROP_PREVIEW_COLOR = (100, 100, 100)
DROP_PREVIEW_BORDER_COLOR = (150, 150, 150)

class Piece:
    def __init__(self, shape, color):
        self.shape = shape
        self.color = color
        self.x = GRID_WIDTH // 2 - len(shape[0]) // 2
        self.y = 0

    def rotate(self):
        return [list(row) for row in zip(*self.shape[::-1])]

class Tetris:
    def __init__(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.score = 0
        self.game_over = False
        self.paused = False
        self.current_piece = self.create_piece()
        self.next_piece = self.create_piece()
        self.update_score(0)

    def create_piece(self):
        shape = random.choice(SHAPES)
        color = random.randint(1, len(COLORS) - 1)
        return Piece(shape, color)

    def update_score(self, lines_cleared):
        points = [0, 100, 300, 500, 800]
        self.score += points[lines_cleared] if lines_cleared < len(points) else 0

    def valid_move(self, piece, offset_x, offset_y, shape=None):
        if shape is None:
            shape = piece.shape

        for y, row in enumerate(shape):
            for x, cell in enumerate(row):
                if cell:
                    new_x = piece.x + x + offset_x
                    new_y = piece.y + y + offset_y

                    if new_x < 0 or new_x >= GRID_WIDTH or new_y >= GRID_HEIGHT:
                        return False

                    if new_y >= 0 and self.grid[new_y][new_x]:
                        return False

        return True

    def get_drop_position(self):
        drop_y = self.current_piece.y
        while self.valid_move(self.current_piece, 0, drop_y - self.current_piece.y + 1):
            drop_y += 1
        return drop_y

    def lock_piece(self):
        for y, row in enumerate(self.current_piece.shape):
            for x, cell in enumerate(row):
                if cell:
                    grid_y = self.current_piece.y + y
                    grid_x = self.current_piece.x + x
                    if grid_y >= 0:
                        self.grid[grid_y][grid_x] = self.current_piece.color

        self.clear_lines()
        self.current_piece = self.next_piece
        self.next_piece = self.create_piece()

        if not self.valid_move(self.current_piece, 0, 0):
            self.game_over = True

    def clear_lines(self):
        lines_cleared = 0

        for y in range(GRID_HEIGHT - 1, -1, -1):
            if all(self.grid[y]):
                del self.grid[y]
                self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
                lines_cleared += 1

        if lines_cleared > 0:
            self.update_score(lines_cleared)

    def move_piece(self, dx, dy):
        if self.valid_move(self.current_piece, dx, dy):
            self.current_piece.x += dx
            self.current_piece.y += dy
            return True
        return False

    def rotate_piece(self):
        rotated = self.current_piece.rotate()

        if self.valid_move(self.current_piece, 0, 0, rotated):
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, -1, 0, rotated):
            self.current_piece.x -= 1
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, 1, 0, rotated):
            self.current_piece.x += 1
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, -2, 0, rotated):
            self.current_piece.x -= 2
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, 2, 0, rotated):
            self.current_piece.x += 2
            self.current_piece.shape = rotated

    def reset(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.score = 0
        self.game_over = False
        self.paused = False
        self.current_piece = self.create_piece()
        self.next_piece = self.create_piece()
        self.update_score(0)

    def get_drop_position(self):
        drop_y = self.current_piece.y
        while self.valid_move(self.current_piece, 0, drop_y - self.current_piece.y + 1):
            drop_y += 1
        return drop_y

    def clear_lines(self):
        lines_cleared = 0

        for y in range(GRID_HEIGHT - 1, -1, -1):
            if all(self.grid[y]):
                del self.grid[y]
                self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
                lines_cleared += 1

        if lines_cleared > 0:
            self.update_score(lines_cleared)

    def move_piece(self, dx, dy):
        if self.valid_move(self.current_piece, dx, dy):
            self.current_piece.x += dx
            self.current_piece.y += dy
            return True
        return False

    def rotate_piece(self):
        rotated = self.current_piece.rotate()

        if self.valid_move(self.current_piece, 0, 0, rotated):
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, -1, 0, rotated):
            self.current_piece.x -= 1
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, 1, 0, rotated):
            self.current_piece.x += 1
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, -2, 0, rotated):
            self.current_piece.x -= 2
            self.current_piece.shape = rotated
        elif self.valid_move(self.current_piece, 2, 0, rotated):
            self.current_piece.x += 2
            self.current_piece.shape = rotated

    def reset(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.score = 0
        self.game_over = False
        self.paused = False
        self.current_piece = self.create_piece()
        self.next_piece = self.create_piece()
        self.update_score(0)

    def get_drop_position(self):
        drop_y = self.current_piece.y
        while self.valid_move(self.current_piece, 0, drop_y - self.current_piece.y + 1):
            drop_y += 1
        return drop_y

    def draw(self, surface):
        surface.fill((30, 30, 30))

        for y, row in enumerate(self.grid):
            for x, color in enumerate(row):
                if color:
                    rect = pygame.Rect(
                        GRID_OFFSET_X + x * BLOCK_SIZE,
                        GRID_OFFSET_Y + y * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                    pygame.draw.rect(surface, COLORS[color], rect)
                    pygame.draw.rect(surface, BLOCK_BORDER_COLOR, rect, BLOCK_BORDER_WIDTH)

        drop_y = self.get_drop_position()
        self.draw_piece(surface, self.current_piece, GRID_OFFSET_X, GRID_OFFSET_Y)
        self.draw_drop_preview(surface, drop_y)

        self.draw_next_piece(surface, self.next_piece, NEXT_PIECE_OFFSET_X, NEXT_PIECE_OFFSET_Y)

        self.draw_ui(surface)

        for x in range(GRID_WIDTH + 1):
            pygame.draw.line(surface, GRID_BORDER_COLOR, (GRID_OFFSET_X + x * BLOCK_SIZE, GRID_OFFSET_Y), (GRID_OFFSET_X + x * BLOCK_SIZE, GRID_OFFSET_Y_END), GRID_BORDER_WIDTH)

        for y in range(GRID_HEIGHT + 1):
            pygame.draw.line(surface, GRID_BORDER_COLOR, (GRID_OFFSET_X, GRID_OFFSET_Y + y * BLOCK_SIZE), (GRID_OFFSET_X + GRID_WIDTH * BLOCK_SIZE, GRID_OFFSET_Y + y * BLOCK_SIZE), GRID_BORDER_WIDTH)

    def draw_piece(self, surface, piece, offset_x, offset_y):
        for y, row in enumerate(piece.shape):
            for x, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(
                        offset_x + (piece.x + x) * BLOCK_SIZE,
                        offset_y + (piece.y + y) * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                    pygame.draw.rect(surface, COLORS[piece.color], rect)
                    pygame.draw.rect(surface, BLOCK_BORDER_COLOR, rect, BLOCK_BORDER_WIDTH)

    def draw_next_piece(self, surface, piece, offset_x, offset_y):
        font = pygame.font.Font(None, 36)
        text = font.render('Siguiente:', True, (255, 255, 255))
        surface.blit(text, (offset_x, offset_y - 40))

        for y, row in enumerate(piece.shape):
            for x, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(
                        offset_x + x * BLOCK_SIZE,
                        offset_y + y * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                    pygame.draw.rect(surface, COLORS[piece.color], rect)
                    pygame.draw.rect(surface, BLOCK_BORDER_COLOR, rect, BLOCK_BORDER_WIDTH)

    def draw_drop_preview(self, surface, drop_y):
        for y, row in enumerate(self.current_piece.shape):
            for x, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(
                        GRID_OFFSET_X + (self.current_piece.x + x) * BLOCK_SIZE,
                        GRID_OFFSET_Y + (drop_y + y) * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                    pygame.draw.rect(surface, DROP_PREVIEW_COLOR, rect)
                    pygame.draw.rect(surface, DROP_PREVIEW_BORDER_COLOR, rect, 1)

    def draw_ui(self, surface):
        font = pygame.font.Font(None, 36)

        score_text = font.render(f'Puntuación: {self.score}', True, (255, 255, 255))
        surface.blit(score_text, (GRID_OFFSET_X, GRID_OFFSET_Y_END + 20))

        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            surface.blit(overlay, (0, 0))

            game_over_text = font.render('¡JUEGO TERMINADO!', True, (255, 0, 0))
            restart_text = font.render('Presiona R para reiniciar', True, (255, 255, 255))

            surface.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
            surface.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2))

        if self.paused:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            surface.blit(overlay, (0, 0))

            pause_text = font.render('PAUSA', True, (255, 255, 255))
            surface.blit(pause_text, (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, SCREEN_HEIGHT // 2))

def main():
    clock = pygame.time.Clock()
    tetris = Tetris()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    tetris.move_piece(-1, 0)
                elif event.key == pygame.K_RIGHT:
                    tetris.move_piece(1, 0)
                elif event.key == pygame.K_DOWN:
                    tetris.move_piece(0, 1)
                elif event.key == pygame.K_UP:
                    tetris.rotate_piece()
                elif event.key == pygame.K_SPACE:
                    while tetris.move_piece(0, 1):
                        pass
                elif event.key == pygame.K_r:
                    tetris.reset()
                elif event.key == pygame.K_p:
                    tetris.paused = not tetris.paused

        if not tetris.game_over and not tetris.paused:
            if pygame.time.get_ticks() % 1000 < 16:
                if not tetris.move_piece(0, 1):
                    tetris.lock_piece()

        tetris.draw(SCREEN)
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == '__main__':
    main()