import pygame
import random
import sys
import game_music

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Game States
START = 0
PLAYING = 1
GAME_OVER = 2

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        
    def draw(self, surface, font):
        pygame.draw.rect(surface, self.current_color, self.rect)
        pygame.draw.rect(surface, WHITE, self.rect, 2)
        
        text_surface = font.render(self.text, True, BLACK)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
        
    def is_hovered(self, pos):
        return self.rect.collidepoint(pos)
    
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


class VolumeButton:
    def __init__(self, x, y, size):
        self.rect = pygame.Rect(x, y, size, size)
        self.size = size
        self.hovered = False
        
    def draw(self, surface, music_enabled):
        # Draw speaker icon
        center_x = self.rect.centerx
        center_y = self.rect.centery
        color = WHITE if music_enabled else GRAY
        
        # Speaker body (rectangle)
        speaker_width = self.size // 3
        speaker_height = self.size // 2
        speaker_rect = pygame.Rect(
            center_x - speaker_width // 2,
            center_y - speaker_height // 2,
            speaker_width,
            speaker_height
        )
        pygame.draw.rect(surface, color, speaker_rect)
        
        # Speaker cone (triangle pointing right)
        if music_enabled:
            points = [
                (center_x + speaker_width // 2, center_y),
                (center_x + self.size // 2 - 2, center_y - self.size // 3),
                (center_x + self.size // 2 - 2, center_y + self.size // 3)
            ]
            pygame.draw.polygon(surface, color, points)
            
            # Sound waves (3 arcs)
            for i in range(1, 4):
                radius = self.size // 3 + i * 3
                pygame.draw.arc(surface, color, 
                              (center_x + self.size // 2 - radius, center_y - radius, 
                               radius * 2, radius * 2),
                              0, 1.5, 2)
        else:
            # Draw X for muted
            line_width = 2
            start_offset = self.size // 4
            end_offset = self.size // 2 - 2
            pygame.draw.line(surface, color, 
                           (center_x + start_offset, center_y - start_offset),
                           (center_x + end_offset, center_y + start_offset), line_width)
            pygame.draw.line(surface, color,
                           (center_x + start_offset, center_y + start_offset),
                           (center_x + end_offset, center_y - start_offset), line_width)
        
        # Draw border
        border_color = LIGHT_GRAY if self.hovered else WHITE
        pygame.draw.rect(surface, border_color, self.rect, 2)
        
    def is_hovered(self, pos):
        self.hovered = self.rect.collidepoint(pos)
        return self.hovered
    
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class Snake:
    def __init__(self):
        self.length = 1
        self.positions = [((WINDOW_WIDTH // 2), (WINDOW_HEIGHT // 2))]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.color = GREEN
        self.score = 0

    def get_head_position(self):
        return self.positions[0]

    def update(self):
        cur = self.get_head_position()
        x, y = self.direction
        new = (((cur[0] + (x * GRID_SIZE)) % WINDOW_WIDTH), 
               (cur[1] + (y * GRID_SIZE)) % WINDOW_HEIGHT)
        
        if len(self.positions) > 2 and new in self.positions[2:]:
            return True  # Game over
        else:
            self.positions.insert(0, new)
            if len(self.positions) > self.length:
                self.positions.pop()
            return False  # Game continues

    def reset(self):
        self.length = 1
        self.positions = [((WINDOW_WIDTH // 2), (WINDOW_HEIGHT // 2))]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.score = 0

    def render(self, surface):
        for p in self.positions:
            pygame.draw.rect(surface, self.color, (p[0], p[1], GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, DARK_GREEN, (p[0], p[1], GRID_SIZE, GRID_SIZE), 1)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = RED
        self.randomize_position()

    def randomize_position(self):
        self.position = (random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                        random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE)

    def render(self, surface):
        pygame.draw.rect(surface, self.color, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, WHITE, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE), 1)

def draw_start_screen(screen, font, button, volume_button):
    screen.fill(BLACK)
    
    # Title
    title_font = pygame.font.Font(None, 72)
    title_text = title_font.render('SNAKE GAME', True, GREEN)
    title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
    screen.blit(title_text, title_rect)
    
    # Instructions
    instruction_text = font.render('Use arrow keys to control the snake', True, WHITE)
    instruction_rect = instruction_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
    screen.blit(instruction_text, instruction_rect)
    
    # Start button
    button.draw(screen, font)
    
    # Volume button
    volume_button.draw(screen, game_music.is_music_enabled())
    
    pygame.display.update()

def draw_game_over_screen(screen, font, button, final_score):
    screen.fill(BLACK)
    
    # Game Over text
    game_over_font = pygame.font.Font(None, 72)
    game_over_text = game_over_font.render('GAME OVER', True, RED)
    game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
    screen.blit(game_over_text, game_over_rect)
    
    # Final score
    score_text = font.render(f'Final Score: {final_score}', True, WHITE)
    score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
    screen.blit(score_text, score_rect)
    
    # Try Again button
    button.draw(screen, font)
    
    pygame.display.update()


def main():
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Snake Game')
    font = pygame.font.Font(None, 36)
    large_font = pygame.font.Font(None, 48)
    
    # Initialize music
    pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
    game_music.init_music()
    
    # Game state
    game_state = START
    
    # Create buttons
    start_button = Button(WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 50, 200, 50, 
                          'Start', GREEN, DARK_GREEN)
    try_again_button = Button(WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 50, 200, 50, 
                              'Try Again?', GREEN, DARK_GREEN)
    
    # Volume button (top right corner)
    volume_button = VolumeButton(WINDOW_WIDTH - 50, 20, 40)
    
    snake = Snake()
    food = Food()

    while True:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    if game_state == START:
                        if start_button.is_clicked(mouse_pos):
                            game_state = PLAYING
                            snake = Snake()
                            food = Food()
                        elif volume_button.is_clicked(mouse_pos):
                            game_music.toggle_music()
                    elif game_state == GAME_OVER and try_again_button.is_clicked(mouse_pos):
                        game_state = PLAYING
                        snake = Snake()
                        food = Food()
            elif event.type == pygame.KEYDOWN and game_state == PLAYING:
                if event.key == pygame.K_UP and snake.direction != DOWN:
                    snake.direction = UP
                elif event.key == pygame.K_DOWN and snake.direction != UP:
                    snake.direction = DOWN
                elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                    snake.direction = LEFT
                elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                    snake.direction = RIGHT

        # Handle button hover effects
        if game_state == START:
            if start_button.is_hovered(mouse_pos):
                start_button.current_color = start_button.hover_color
            else:
                start_button.current_color = start_button.color
            volume_button.is_hovered(mouse_pos)
        elif game_state == GAME_OVER:
            if try_again_button.is_hovered(mouse_pos):
                try_again_button.current_color = try_again_button.hover_color
            else:
                try_again_button.current_color = try_again_button.color

        # Game state handling
        if game_state == START:
            draw_start_screen(screen, large_font, start_button, volume_button)
        elif game_state == GAME_OVER:
            draw_game_over_screen(screen, large_font, try_again_button, snake.score)
        elif game_state == PLAYING:
            # Update game
            game_over = snake.update()
            
            if game_over:
                game_state = GAME_OVER
            else:
                # Check if snake ate the food
                if snake.get_head_position() == food.position:
                    snake.length += 1
                    snake.score += 10
                    food.randomize_position()
                    # Make sure food doesn't spawn on snake
                    while food.position in snake.positions:
                        food.randomize_position()

                # Render game
                screen.fill(BLACK)
                snake.render(screen)
                food.render(screen)
                
                # Display score
                score_text = font.render(f'Score: {snake.score}', True, WHITE)
                screen.blit(score_text, (10, 10))
                
                pygame.display.update()
        
        clock.tick(10)  # Game speed (frames per second)
        
        # Keep music looping if using generated soundtrack
        game_music.update_music_loop()

if __name__ == '__main__':
    main()
