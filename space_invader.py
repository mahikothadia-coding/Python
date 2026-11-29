import math
import random
import pygame

# Constants
S_W = 800
S_H = 500
P_S_X = 370
P_S_Y = 380
E_S_Y_MIN = 50
E_S_Y_MAX = 150
E_S_X = 4
E_S_Y = 40
B_S_Y = 10
C_D = 27

# Initialize Pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((S_W, S_H))

# Background
background = pygame.image.load('background.png')

# Caption and Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

# Player
playerImg = pygame.image.load('player.png')
playerX = P_S_X
playerY = P_S_Y
playerX_change = 0

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for _i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, S_W - 64))  # 64 is the size of the enemy
    enemyY.append(random.randint(E_S_Y_MIN, E_S_Y_MAX))
    enemyX_change.append(E_S_X)
    enemyY_change.append(E_S_Y)

# Bullet
bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = P_S_Y
bulletX_change = 0
bulletY_change = B_S_Y
bullet_state = "ready"

# Score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10

# Level, Lives and Level Banner
level = 1
lives = 3
banner = 0

# Game Over Text
over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    # Display the current score on the screen.
    score = font.render("Score : " + str(score_value) + "   Level : " + str(level), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    # Display the game over text
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def player(x, y):
    # Draw the player on the screen
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    # Draw an enemy on the screen
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    # Fire a bullet from the player's position
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    # Check if there is a collision between the enemy and a bullet
    distance = math.sqrt((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2)
    return distance < C_D

#Game loop
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
          running = False
      if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_LEFT or event.key == pygame.K_a:
              playerX_change = -5
          if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
              playerX_change = 5
          if event.key == pygame.K_SPACE and bullet_state == "ready":
              bulletX = playerX
              fire_bullet(bulletX, bulletY)
      if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT, pygame.K_a, pygame.K_d]:
          playerX_change = 0

    # Player Movement
    playerX += playerX_change * (1 + level / 10)  # the rocket gets faster with each level
    playerX = max(0, min(playerX, S_W - 64))  # 64 is the size of the player

    # Enemy Movement
    for i in range(num_of_enemies):
        if lives <= 0:  # Game Over Condition
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over_text()
            break

        if enemyY[i] > 340:  # an enemy reached the bottom: lose a life
            lives -= 1
            enemyY[i] = E_S_Y_MIN

        enemyX[i] += enemyX_change[i] * (1 + (level - 1) / 5)  # the enemies get faster with each level
        if enemyX[i] <= 0 or enemyX[i] >= S_W - 64:
            enemyX_change[i] *= -1
            enemyY[i] += enemyY_change[i]

        # Collision Check
        if isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
            bulletY = P_S_Y
            bullet_state = "ready"
            score_value += 1
            if score_value % 5 == 0:  # level up every 5 points
                level += 1
                banner = 60  # show the LEVEL text for 60 frames (1 second)
            enemyX[i] = random.randint(0, S_W - 64)
            enemyY[i] = random.randint(E_S_Y_MIN, E_S_Y_MAX)

        enemy(enemyX[i], enemyY[i], i)

    # Bullet Movement
    if bulletY <= 0:
        bulletY = P_S_Y
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= min(bulletY_change + level, 20)  # faster bullet with each level, but not too fast

    player(playerX, playerY)
    show_score(textX, textY)
    for k in range(lives):  # one small rocket for each life
        screen.blit(pygame.transform.scale(playerImg, (32, 32)), (750 - k * 40, 10))
    if banner > 0:  # the LEVEL text, shown for 60 frames
        banner -= 1
        screen.blit(over_font.render("LEVEL " + str(level), True, (255, 255, 0)), (250, 200))
    pygame.display.update()



      
        

