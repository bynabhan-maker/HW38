import pygame
pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame homework.38")
BACKGROUND_COLOR = (240, 240, 240)
PLAYER_COLOR = (0, 102, 204)
TARGET_COLOR = (204, 0, 0)

class RectSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, start_x, start_y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = start_x
        self.rect.y = start_y

    def update_position(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy
    
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

player = RectSprite(PLAYER_COLOR, 50, 50, 150, 275)
static_box = RectSprite(TARGET_COLOR, 70, 70, 550, 265)
all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(static_box)

clock = pygame.time.Clock()
PLAYER_SPEED = 5
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    movement_x = 0
    movement_y = 0

    if keys[pygame.K_LEFT]:
        movement_x = -PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        movement_x = PLAYER_SPEED
    if keys[pygame.K_UP]:
        movement_y = -PLAYER_SPEED
    if keys[pygame.K_DOWN]:
        movement_y = PLAYER_SPEED

    player.update_position(movement_x, movement_y)
    screen.fill(BACKGROUND_COLOR)
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(90)
pygame.quit()