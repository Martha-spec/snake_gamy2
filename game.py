import pygame
import sys
import random

# --- Initialize ---
pygame.init()

# --- Screen setup ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
CELL_SIZE = 20
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(" Snake Game")

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (30, 30, 30)

# --- Clock & Font ---
clock = pygame.time.Clock()
font = pygame.font.Font(None, 48)

# --- Game state ---
running = True
paused = False


# --- Helper functions ---
def draw_text(text, color, y_offset=0, size=74):
    """Draw centered text on the screen."""
    font_obj = pygame.font.Font(None, size)
    text_surface = font_obj.render(text, True, color)
    screen.blit(
        text_surface,
        (SCREEN_WIDTH // 2 - text_surface.get_width() // 2,
         SCREEN_HEIGHT // 2 - text_surface.get_height() // 2 + y_offset),
    )


def show_start_menu():
    """Start menu before the game begins."""
    while True:
        screen.fill(WHITE)
        draw_text(" Snake Game", BLACK, -50)
        draw_text("Press ENTER to Start", BLACK, 50, 48)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                return


def show_game_over(score):
    """Game over screen."""
    while True:
        screen.fill(WHITE)
        draw_text("GAME OVER!", RED, -60)
        draw_text(f"Score: {score}", BLACK, 10, 48)
        draw_text("Press ENTER to Play Again", BLACK, 80, 36)
        draw_text("Press ESC to Quit", BLACK, 120, 36)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    main_game()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def pause_menu():
    """Pause the game."""
    global paused
    while paused:
        screen.fill(GRAY)
        draw_text("Paused", WHITE, -50)
        draw_text("Press C to Continue", WHITE, 50, 48)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_c:
                paused = False


def main_game():
    """The actual snake gameplay loop."""
    global paused

    # Initial snake and food
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = "RIGHT"
    food = (random.randrange(0, SCREEN_WIDTH // CELL_SIZE) * CELL_SIZE,
            random.randrange(0, SCREEN_HEIGHT // CELL_SIZE) * CELL_SIZE)
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                if event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                if event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                if event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"
                if event.key == pygame.K_p:
                    paused = True
                    pause_menu()

        # Move snake
        x, y = snake[0]
        if direction == "UP":
            y -= CELL_SIZE
        if direction == "DOWN":
            y += CELL_SIZE
        if direction == "LEFT":
            x -= CELL_SIZE
        if direction == "RIGHT":
            x += CELL_SIZE
        new_head = (x, y)

        # Check for collision
        if (
            x < 0
            or y < 0
            or x >= SCREEN_WIDTH
            or y >= SCREEN_HEIGHT
            or new_head in snake
        ):
            show_game_over(score)

        # Add new head
        snake.insert(0, new_head)

        # Check food
        if new_head == food:
            score += 1
            food = (random.randrange(0, SCREEN_WIDTH // CELL_SIZE) * CELL_SIZE,
                    random.randrange(0, SCREEN_HEIGHT // CELL_SIZE) * CELL_SIZE)
        else:
            snake.pop()  # remove tail if no food eaten

        # Draw everything
        screen.fill(BLACK)
        for segment in snake:
            pygame.draw.rect(screen, GREEN, (*segment, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, RED, (*food, CELL_SIZE, CELL_SIZE))

        # Draw score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(10)  # Snake speed


# --- Run Game ---
show_start_menu()
main_game()
