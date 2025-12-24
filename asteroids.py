import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 1200, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Asteroids")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)  # For bullets

# Bullet class
class Bullet:
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = 10
        self.radius = 4
        self.lifetime = 75  # Frames until bullet is removed

    def update(self):
        # Move bullet in the direction it was fired
        self.x += math.cos(self.angle) * self.speed
        self.y -= math.sin(self.angle) * self.speed
        
        # Wrap around screen edges
        if self.x < 0: self.x = WIDTH
        if self.x > WIDTH: self.x = 0
        if self.y < 0: self.y = HEIGHT
        if self.y > HEIGHT: self.y = 0
        
        self.lifetime -= 1
        return self.lifetime <= 0  # Only remove when lifetime expires

    def draw(self, surface):
        pygame.draw.circle(surface, YELLOW, (int(self.x), int(self.y)), self.radius)

# Load and prepare the player sprite
def load_sprite(path, size=(50, 50)):
    try:
        sprite = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(sprite, size)
    except pygame.error as e:
        print(f"Error loading image: {e}")
        # Create a placeholder surface if image loading fails
        surface = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.polygon(surface, WHITE, [(25, 0), (0, 50), (50, 50)])
        return surface

# Player properties
player_pos = [WIDTH // 2, HEIGHT // 2]
player_angle = 0
player_rotation_speed = 3
player_sprite = load_sprite("Spaceship_6.png", (60, 60))
player_velocity = [0, 0]
player_acceleration = 0.1
player_max_speed = 5
player_friction = 0.98

# Bullet properties
bullets = []

def draw_player(surface, sprite, position, angle):
    """Draw the player's sprite at the given position and angle"""
    rotated_sprite = pygame.transform.rotate(sprite, math.degrees(angle) + 90)
    rect = rotated_sprite.get_rect(center=position)
    surface.blit(rotated_sprite, rect.topleft)

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Get the state of all keyboard keys
    keys = pygame.key.get_pressed()
    
    # Rotate left/right with arrow keys
    if keys[pygame.K_LEFT]:
        player_angle += math.radians(player_rotation_speed)
    if keys[pygame.K_RIGHT]:
        player_angle -= math.radians(player_rotation_speed)
    
    # Handle acceleration with up arrow
    if keys[pygame.K_UP]:
        player_velocity[0] += math.cos(player_angle) * player_acceleration
        player_velocity[1] -= math.sin(player_angle) * player_acceleration

    # Update position
    player_pos[0] += player_velocity[0]
    player_pos[1] += player_velocity[1]

    # Apply friction
    player_velocity[0] *= player_friction
    player_velocity[1] *= player_friction

    # Wrap around screen edges
    if player_pos[0] < 0: player_pos[0] = WIDTH
    if player_pos[0] > WIDTH: player_pos[0] = 0
    if player_pos[1] < 0: player_pos[1] = HEIGHT
    if player_pos[1] > HEIGHT: player_pos[1] = 0
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Create a new bullet at the ship's position, pointing in the ship's direction
                bullet_x = player_pos[0] + math.cos(player_angle) * 30  # 30 pixels in front of ship
                bullet_y = player_pos[1] - math.sin(player_angle) * 30
                bullets.append(Bullet(bullet_x, bullet_y, player_angle))
    
    # Update bullets (remove those that have expired)
    bullets = [bullet for bullet in bullets if not bullet.update()]
    
    # Clear the screen
    screen.fill(BLACK)
    
    # Draw all bullets
    for bullet in bullets:
        bullet.draw(screen)
    
    # Draw the player's ship
    draw_player(screen, player_sprite, player_pos, player_angle)
    
    # Update the display
    pygame.display.flip()
    
    # Cap the frame rate
    clock.tick(60)

pygame.quit()
sys.exit()