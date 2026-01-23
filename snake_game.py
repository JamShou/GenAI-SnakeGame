import pygame
import random
import sys
import math
import asyncio

# Initialize Pygame
pygame.init()

# Platform detection for web
try:
    import platform
    IS_WEB = platform.system() == "Emscripten"
except:
    IS_WEB = sys.platform == "emscripten"

# Import game_music for both web and desktop
import game_music

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE

# Retro 1980s Synthwave Color Palette
DARK_BG = (5, 5, 20)  # Very dark blue background
NEON_PURPLE = (255, 0, 255)  # Magenta
NEON_PINK = (255, 20, 147)  # Deep pink
NEON_CYAN = (0, 255, 255)  # Cyan accent
PURPLE_GLOW = (138, 43, 226)  # Purple
MAGENTA_GLOW = (255, 0, 150)  # Bright magenta
DARK_PURPLE = (75, 0, 130)  # Dark purple
NEON_GREEN = (0, 255, 0)  # Bright green for special food
NEON_RED = (255, 0, 0)  # Bright red for spikes
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Game States
START = 0
PLAYING = 1
GAME_OVER = 2

# Touch control button class
class TouchButton:
    def __init__(self, x, y, width, height, direction, symbol):
        self.rect = pygame.Rect(x, y, width, height)
        self.direction = direction
        self.symbol = symbol
        self.pressed = False
        self.alpha = 120  # Semi-transparent
    
    def draw(self, surface, frame_count=0):
        # Create semi-transparent surface
        button_surf = pygame.Surface((self.rect.width, self.rect.height))
        button_surf.set_alpha(self.alpha if not self.pressed else 200)
        
        # Draw button background
        color = NEON_CYAN if not self.pressed else NEON_PURPLE
        button_surf.fill(DARK_PURPLE)
        pygame.draw.rect(button_surf, color, (0, 0, self.rect.width, self.rect.height), 3)
        
        # Draw symbol (arrow)
        center_x = self.rect.width // 2
        center_y = self.rect.height // 2
        
        if self.direction == UP:
            points = [(center_x, center_y - 15), (center_x - 12, center_y + 10), (center_x + 12, center_y + 10)]
        elif self.direction == DOWN:
            points = [(center_x, center_y + 15), (center_x - 12, center_y - 10), (center_x + 12, center_y - 10)]
        elif self.direction == LEFT:
            points = [(center_x - 15, center_y), (center_x + 10, center_y - 12), (center_x + 10, center_y + 12)]
        elif self.direction == RIGHT:
            points = [(center_x + 15, center_y), (center_x - 10, center_y - 12), (center_x - 10, center_y + 12)]
        
        pygame.draw.polygon(button_surf, color, points)
        surface.blit(button_surf, self.rect.topleft)
    
    def is_pressed(self, pos):
        return self.rect.collidepoint(pos)

def draw_glow_text(surface, font, text, pos, color, glow_color, pulse=0):
    """Draw text with glowing effect and optional pulse"""
    # Calculate pulse intensity
    pulse_intensity = int(20 * (1 + math.sin(pulse)))
    
    # Draw glow layers (multiple passes for neon effect)
    for i in range(5, 0, -1):
        glow_alpha = 30 - i * 5 + pulse_intensity
        glow_surf = font.render(text, True, glow_color)
        glow_surf.set_alpha(min(255, glow_alpha))
        offset = i
        surface.blit(glow_surf, (pos[0] - offset, pos[1] - offset))
        surface.blit(glow_surf, (pos[0] + offset, pos[1] - offset))
        surface.blit(glow_surf, (pos[0] - offset, pos[1] + offset))
        surface.blit(glow_surf, (pos[0] + offset, pos[1] + offset))
    
    # Draw main text
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, pos)

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.pulse_time = 0
        
    def draw(self, surface, font, frame_count=0):
        self.pulse_time = frame_count * 0.1
        
        # Glowing border effect
        border_glow = int(10 * (1 + math.sin(self.pulse_time)))
        for i in range(3):
            glow_rect = pygame.Rect(
                self.rect.x - i - border_glow // 10,
                self.rect.y - i - border_glow // 10,
                self.rect.width + (i + border_glow // 10) * 2,
                self.rect.height + (i + border_glow // 10) * 2
            )
            pygame.draw.rect(surface, self.current_color, glow_rect, 2)
        
        # Button background (semi-transparent)
        button_surf = pygame.Surface((self.rect.width, self.rect.height))
        button_surf.set_alpha(180)
        button_surf.fill(DARK_PURPLE)
        surface.blit(button_surf, self.rect)
        
        # Border
        pygame.draw.rect(surface, self.current_color, self.rect, 2)
        
        # Text with glow
        text_surf = font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect()
        text_pos = (
            self.rect.centerx - text_rect.width // 2,
            self.rect.centery - text_rect.height // 2
        )
        draw_glow_text(surface, font, self.text, text_pos, WHITE, self.current_color, self.pulse_time)
        
    def is_hovered(self, pos):
        return self.rect.collidepoint(pos)
    
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


class VolumeButton:
    def __init__(self, x, y, size):
        self.rect = pygame.Rect(x, y, size, size)
        self.size = size
        self.hovered = False
        self.pulse_time = 0
        
    def draw(self, surface, music_enabled, frame_count=0):
        self.pulse_time = frame_count * 0.1
        center_x = self.rect.centerx
        center_y = self.rect.centery
        color = NEON_PURPLE if music_enabled else GRAY
        
        # Glow effect when enabled
        if music_enabled:
            pulse_intensity = int(15 * (1 + math.sin(self.pulse_time)))
            for i in range(3):
                glow_rect = pygame.Rect(
                    self.rect.x - i - pulse_intensity // 10,
                    self.rect.y - i - pulse_intensity // 10,
                    self.rect.width + (i + pulse_intensity // 10) * 2,
                    self.rect.height + (i + pulse_intensity // 10) * 2
                )
                pygame.draw.rect(surface, color, glow_rect, 2)
        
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
            
            # Sound waves (3 arcs with glow)
            for i in range(1, 4):
                radius = self.size // 3 + i * 3
                pygame.draw.arc(surface, color, 
                              (center_x + self.size // 2 - radius, center_y - radius, 
                               radius * 2, radius * 2),
                              0, 1.5, 3)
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
        border_color = NEON_CYAN if self.hovered else color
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
        self.color = NEON_CYAN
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

    def render(self, surface, frame_count=0):
        # Draw body segments with gradient effect
        for i, p in enumerate(self.positions):
            # Head gets brighter glow
            if i == 0:
                # Glow effect for head
                for glow_size in range(3, 0, -1):
                    glow_rect = pygame.Rect(
                        p[0] - glow_size,
                        p[1] - glow_size,
                        GRID_SIZE + glow_size * 2,
                        GRID_SIZE + glow_size * 2
                    )
                    glow_surf = pygame.Surface((GRID_SIZE + glow_size * 2, GRID_SIZE + glow_size * 2))
                    glow_surf.set_alpha(50 - glow_size * 15)
                    glow_surf.fill(NEON_CYAN)
                    surface.blit(glow_surf, (p[0] - glow_size, p[1] - glow_size))
                
                # Head
                pygame.draw.rect(surface, NEON_CYAN, (p[0], p[1], GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(surface, WHITE, (p[0], p[1], GRID_SIZE, GRID_SIZE), 1)
            else:
                # Body segments with fading intensity
                intensity = max(100, 255 - i * 10)
                body_color = (0, min(255, intensity), min(255, intensity))
                pygame.draw.rect(surface, body_color, (p[0], p[1], GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(surface, NEON_CYAN, (p[0], p[1], GRID_SIZE, GRID_SIZE), 1)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = NEON_PINK
        self.randomize_position()
        self.pulse_time = 0

    def randomize_position(self):
        self.position = (random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                        random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE)

    def render(self, surface, frame_count=0):
        self.pulse_time = frame_count * 0.2
        pulse_size = int(3 * (1 + math.sin(self.pulse_time)))
        
        # Glowing effect
        for i in range(5, 0, -1):
            glow_rect = pygame.Rect(
                self.position[0] - i - pulse_size,
                self.position[1] - i - pulse_size,
                GRID_SIZE + (i + pulse_size) * 2,
                GRID_SIZE + (i + pulse_size) * 2
            )
            glow_surf = pygame.Surface((GRID_SIZE + (i + pulse_size) * 2, GRID_SIZE + (i + pulse_size) * 2))
            glow_surf.set_alpha(40 - i * 7)
            glow_surf.fill(NEON_PINK)
            surface.blit(glow_surf, (self.position[0] - i - pulse_size, self.position[1] - i - pulse_size))
        
        # Food square
        pygame.draw.rect(surface, NEON_PINK, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, MAGENTA_GLOW, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE), 2)


class SpecialFood:
    def __init__(self):
        self.position = None
        self.color = NEON_GREEN
        self.active = False
        self.pulse_time = 0

    def spawn(self, snake_positions, spike_positions, regular_food_pos):
        """Spawn the special food at a random position"""
        self.position = (random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                        random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
        # Make sure it doesn't spawn on snake, spikes, or regular food
        while (self.position in snake_positions or 
               self.position in spike_positions or 
               self.position == regular_food_pos):
            self.position = (random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                            random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
        self.active = True

    def collect(self):
        """Collect the special food"""
        self.active = False
        self.position = None

    def render(self, surface, frame_count=0):
        if not self.active or self.position is None:
            return
            
        self.pulse_time = frame_count * 0.25
        pulse_size = int(5 * (1 + math.sin(self.pulse_time)))
        
        # Extra bright glowing effect
        for i in range(8, 0, -1):
            glow_rect = pygame.Rect(
                self.position[0] - i - pulse_size,
                self.position[1] - i - pulse_size,
                GRID_SIZE + (i + pulse_size) * 2,
                GRID_SIZE + (i + pulse_size) * 2
            )
            glow_surf = pygame.Surface((GRID_SIZE + (i + pulse_size) * 2, GRID_SIZE + (i + pulse_size) * 2))
            glow_surf.set_alpha(50 - i * 5)
            glow_surf.fill(NEON_GREEN)
            surface.blit(glow_surf, (self.position[0] - i - pulse_size, self.position[1] - i - pulse_size))
        
        # Special food square (larger looking)
        pygame.draw.rect(surface, NEON_GREEN, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, WHITE, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE), 3)


class Spike:
    def __init__(self):
        self.positions = []
        self.color = NEON_RED
        self.pulse_time = 0

    def spawn(self, snake_positions, food_pos, special_food_pos):
        """Spawn a new spike at a random position"""
        position = (random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                   random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
        # Make sure it doesn't spawn on snake or food
        while (position in snake_positions or 
               position == food_pos or 
               position == special_food_pos or
               position in self.positions):
            position = (random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                       random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
        self.positions.append(position)

    def check_collision(self, pos):
        """Check if position collides with any spike"""
        return pos in self.positions

    def render(self, surface, frame_count=0):
        self.pulse_time = frame_count * 0.2
        
        for position in self.positions:
            pulse_size = int(3 * (1 + math.sin(self.pulse_time)))
            
            # Red glowing danger effect
            for i in range(6, 0, -1):
                glow_rect = pygame.Rect(
                    position[0] - i - pulse_size,
                    position[1] - i - pulse_size,
                    GRID_SIZE + (i + pulse_size) * 2,
                    GRID_SIZE + (i + pulse_size) * 2
                )
                glow_surf = pygame.Surface((GRID_SIZE + (i + pulse_size) * 2, GRID_SIZE + (i + pulse_size) * 2))
                glow_surf.set_alpha(45 - i * 6)
                glow_surf.fill(NEON_RED)
                surface.blit(glow_surf, (position[0] - i - pulse_size, position[1] - i - pulse_size))
            
            # Spike with X pattern
            pygame.draw.rect(surface, NEON_RED, 
                            (position[0], position[1], GRID_SIZE, GRID_SIZE))
            # Draw X pattern
            pygame.draw.line(surface, WHITE, 
                           (position[0] + 2, position[1] + 2),
                           (position[0] + GRID_SIZE - 2, position[1] + GRID_SIZE - 2), 3)
            pygame.draw.line(surface, WHITE,
                           (position[0] + 2, position[1] + GRID_SIZE - 2),
                           (position[0] + GRID_SIZE - 2, position[1] + 2), 3)


def draw_start_screen(screen, font, button, volume_button, frame_count=0):
    screen.fill(DARK_BG)
    
    # Draw grid lines for retro effect
    for x in range(0, WINDOW_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (10, 10, 30), (x, 0), (x, WINDOW_HEIGHT), 1)
    for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (10, 10, 30), (0, y), (WINDOW_WIDTH, y), 1)
    
    # Title with glow and pulse
    title_font = pygame.font.Font(None, 72)
    title_text = 'SNAKE GAME'
    title_surf = title_font.render(title_text, True, NEON_PURPLE)
    title_rect = title_surf.get_rect()
    title_pos = (WINDOW_WIDTH // 2 - title_rect.width // 2, WINDOW_HEIGHT // 2 - 100)
    draw_glow_text(screen, title_font, title_text, title_pos,
                  NEON_PURPLE, MAGENTA_GLOW, frame_count * 0.15)
    
    # Instructions
    instruction_text = 'Use arrow keys to control the snake'
    instruction_surf = font.render(instruction_text, True, NEON_CYAN)
    instruction_rect = instruction_surf.get_rect()
    instruction_pos = (WINDOW_WIDTH // 2 - instruction_rect.width // 2, WINDOW_HEIGHT // 2 - 30)
    draw_glow_text(screen, font, instruction_text, instruction_pos,
                  NEON_CYAN, PURPLE_GLOW, frame_count * 0.1)
    
    # Start button
    button.draw(screen, font, frame_count)
    
    # Volume button
    volume_button.draw(screen, game_music.is_music_enabled(), frame_count)
    
    pygame.display.update()

def draw_game_over_screen(screen, font, button, final_score, frame_count=0):
    screen.fill(DARK_BG)
    
    # Draw grid lines
    for x in range(0, WINDOW_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (10, 10, 30), (x, 0), (x, WINDOW_HEIGHT), 1)
    for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (10, 10, 30), (0, y), (WINDOW_WIDTH, y), 1)
    
    # Game Over text with flicker effect
    game_over_font = pygame.font.Font(None, 72)
    flicker = int(30 * abs(math.sin(frame_count * 0.3)))
    game_over_text = 'GAME OVER'
    game_over_surf = game_over_font.render(game_over_text, True, NEON_PINK)
    game_over_rect = game_over_surf.get_rect()
    game_over_pos = (WINDOW_WIDTH // 2 - game_over_rect.width // 2, WINDOW_HEIGHT // 2 - 100)
    draw_glow_text(screen, game_over_font, game_over_text, game_over_pos,
                  (255 - flicker, 0, 150 - flicker), NEON_PINK, frame_count * 0.2)
    
    # Final score
    score_text_str = f'Final Score: {final_score}'
    score_surf = font.render(score_text_str, True, NEON_CYAN)
    score_rect = score_surf.get_rect()
    score_pos = (WINDOW_WIDTH // 2 - score_rect.width // 2, WINDOW_HEIGHT // 2 - 30)
    draw_glow_text(screen, font, score_text_str, score_pos,
                  NEON_CYAN, PURPLE_GLOW, frame_count * 0.1)
    
    # Try Again button
    button.draw(screen, font, frame_count)
    
    pygame.display.update()


async def main():
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Snake Game - Retro Synthwave')
    
    # Use pixelated font (pygame's default font is already pixelated)
    font = pygame.font.Font(None, 36)
    large_font = pygame.font.Font(None, 48)
    
    # Initialize music mixer (but don't start music yet - wait for user interaction)
    pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
    # Music will start when user clicks "Start" button (browser autoplay requirement)
    
    # Game state
    game_state = START
    frame_count = 0
    
    # Create buttons with synthwave colors
    start_button = Button(WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 50, 200, 50, 
                          'Start', NEON_PURPLE, MAGENTA_GLOW)
    try_again_button = Button(WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 50, 200, 50, 
                              'Try Again?', NEON_PURPLE, MAGENTA_GLOW)
    
    # Volume button (top right corner)
    volume_button = VolumeButton(WINDOW_WIDTH - 50, 20, 40)
    
    snake = Snake()
    food = Food()
    special_food = SpecialFood()
    spikes = Spike()
    
    # Track if we've switched to game over music
    game_over_music_played = False
    
    # Timers for special items (in seconds)
    special_food_timer = 0
    spike_timer = 0
    last_time = pygame.time.get_ticks()
    
    # Create touch control buttons (for mobile) - centered at bottom
    button_size = 80  # Bigger buttons for easier touch
    button_margin = 15
    
    # Calculate center position for button layout
    # Layout:    [↑]
    #        [←] [↓] [→]
    center_x = WINDOW_WIDTH // 2
    bottom_y = WINDOW_HEIGHT - button_size - button_margin
    top_y = WINDOW_HEIGHT - button_size * 2 - button_margin * 2
    
    touch_buttons = [
        # UP button (centered, top row)
        TouchButton(center_x - button_size // 2, 
                   top_y, 
                   button_size, button_size, UP, "↑"),
        # DOWN button (centered, bottom row)
        TouchButton(center_x - button_size // 2, 
                   bottom_y, 
                   button_size, button_size, DOWN, "↓"),
        # LEFT button (left of center, bottom row)
        TouchButton(center_x - button_size - button_margin - button_size // 2, 
                   bottom_y, 
                   button_size, button_size, LEFT, "←"),
        # RIGHT button (right of center, bottom row)
        TouchButton(center_x + button_margin + button_size // 2, 
                   bottom_y, 
                   button_size, button_size, RIGHT, "→"),
    ]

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
                            special_food = SpecialFood()
                            spikes = Spike()
                            special_food_timer = 0
                            spike_timer = 0
                            last_time = pygame.time.get_ticks()
                            # Start music on user interaction (required for web browsers)
                            print("Starting music after user click...")
                            game_music.init_music()
                        elif volume_button.is_clicked(mouse_pos):
                            game_music.toggle_music()
                    elif game_state == GAME_OVER and try_again_button.is_clicked(mouse_pos):
                        game_state = PLAYING
                        snake = Snake()
                        food = Food()
                        special_food = SpecialFood()
                        spikes = Spike()
                        special_food_timer = 0
                        spike_timer = 0
                        last_time = pygame.time.get_ticks()
                        # Switch back to main music
                        game_music.init_music()
                        game_over_music_played = False
            elif event.type == pygame.KEYDOWN and game_state == PLAYING:
                if event.key == pygame.K_UP and snake.direction != DOWN:
                    snake.direction = UP
                elif event.key == pygame.K_DOWN and snake.direction != UP:
                    snake.direction = DOWN
                elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                    snake.direction = LEFT
                elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                    snake.direction = RIGHT
        
        # Handle touch controls (for mobile/web)
        mouse_buttons = pygame.mouse.get_pressed()
        if mouse_buttons[0] and game_state == PLAYING:  # Left mouse button
            mouse_pos = pygame.mouse.get_pos()
            for button in touch_buttons:
                if button.is_pressed(mouse_pos):
                    new_dir = button.direction
                    # Check if direction is valid (not opposite)
                    if new_dir == UP and snake.direction != DOWN:
                        snake.direction = UP
                        button.pressed = True
                    elif new_dir == DOWN and snake.direction != UP:
                        snake.direction = DOWN
                        button.pressed = True
                    elif new_dir == LEFT and snake.direction != RIGHT:
                        snake.direction = LEFT
                        button.pressed = True
                    elif new_dir == RIGHT and snake.direction != LEFT:
                        snake.direction = RIGHT
                        button.pressed = True
                else:
                    button.pressed = False
        else:
            for button in touch_buttons:
                button.pressed = False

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
            draw_start_screen(screen, large_font, start_button, volume_button, frame_count)
        elif game_state == GAME_OVER:
            draw_game_over_screen(screen, large_font, try_again_button, snake.score, frame_count)
        elif game_state == PLAYING:
            # Update timers
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - last_time) / 1000.0  # Convert to seconds
            last_time = current_time
            
            special_food_timer += delta_time
            spike_timer += delta_time
            
            # Spawn special food every 30 seconds
            if special_food_timer >= 30.0 and not special_food.active:
                special_food.spawn(snake.positions, spikes.positions, food.position)
                special_food_timer = 0
            
            # Spawn spike every 60 seconds
            if spike_timer >= 60.0:
                special_food_pos = special_food.position if special_food.active else None
                spikes.spawn(snake.positions, food.position, special_food_pos)
                spike_timer = 0
            
            # Update game
            game_over = snake.update()
            
            # Check if snake hit a spike
            if spikes.check_collision(snake.get_head_position()):
                game_over = True
            
            if game_over:
                game_state = GAME_OVER
                # Switch to game over music (only once)
                if not game_over_music_played:
                    game_music.init_game_over_music()
                    game_over_music_played = True
            else:
                # Check if snake ate the regular food
                if snake.get_head_position() == food.position:
                    snake.length += 1
                    snake.score += 10
                    food.randomize_position()
                    # Make sure food doesn't spawn on snake or spikes
                    while food.position in snake.positions or food.position in spikes.positions:
                        food.randomize_position()
                
                # Check if snake ate the special food
                if special_food.active and snake.get_head_position() == special_food.position:
                    snake.length += 3  # Grow by 3 squares
                    snake.score += 100  # 100 points
                    special_food.collect()
                    special_food_timer = 0  # Reset timer

                # Render game
                screen.fill(DARK_BG)
                
                # Draw grid lines
                for x in range(0, WINDOW_WIDTH, GRID_SIZE):
                    pygame.draw.line(screen, (10, 10, 30), (x, 0), (x, WINDOW_HEIGHT), 1)
                for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
                    pygame.draw.line(screen, (10, 10, 30), (0, y), (WINDOW_WIDTH, y), 1)
                
                snake.render(screen, frame_count)
                food.render(screen, frame_count)
                special_food.render(screen, frame_count)
                spikes.render(screen, frame_count)
                
                # Display score with glow
                score_text_str = f'Score: {snake.score}'
                draw_glow_text(screen, font, score_text_str, (10, 10), 
                              NEON_CYAN, PURPLE_GLOW, frame_count * 0.1)
                
                # Draw touch controls
                for button in touch_buttons:
                    button.draw(screen, frame_count)
                
                pygame.display.update()
        
        frame_count += 1
        clock.tick(10)  # Game speed (frames per second)
        
        # Keep music looping if using generated soundtrack
        game_music.update_music_loop()
        
        # Yield control for web (required for Pygbag)
        await asyncio.sleep(0)

if __name__ == '__main__':
    asyncio.run(main())
