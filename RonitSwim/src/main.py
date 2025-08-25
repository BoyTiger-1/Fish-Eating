# Import required libraries
import pygame
import random
import os
import sys
#ALL SPRITES WERE AI GENERATED, EXCEPT HEART.PNG WHICH WAS FOUND ONLINE

# Set up file paths for assets
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "..", "assets")
ASSETS_DIR = os.path.normpath(ASSETS_DIR) 

# Class for creating bubble effects
class Bubble():
    def __init__(self, x, y):
        # Initialize bubble position
        self.x = x
        self.y = y
        # Random speed for bubble movement
        self.speed = random.randint(1, 3)
        # Load bubble image
        self.pic = pygame.image.load(os.path.join(ASSETS_DIR, "Bubble.png"))
        # Track if bubble is still on screen
        self.on_screen = True

        # Scale bubble to appropriate size
        self.pic = pygame.transform.scale (self.pic, (15, 15))

    def update(self, screen):
        # Move bubble upward
        self.y -= self.speed
        # Draw bubble on screen
        screen.blit(self.pic, (self.x, self.y))

        # Remove bubble if it goes off screen
        if self.y < -self.pic.get_height():
            self.on_screen = False

# Class for enemy fish
class Enemy():
    def __init__(self, x, y, speed, size):
        # Initialize enemy position and properties
        self.x = x
        self.y = y
        # Randomly choose enemy type (4 different fish types)
        self.type = random.randint(0, 3)
        # Load appropriate fish images based on type
        if self.type == 0:
            self.pic = pygame.image.load(os.path.join(ASSETS_DIR, "Fish01_A.png"))
            self.pic2 = pygame.image.load(os.path.join(ASSETS_DIR, "Fish01_B.png"))
        if self.type == 1:
            self.pic = pygame.image.load(os.path.join(ASSETS_DIR, "Fish02_A.png"))
            self.pic2 = pygame.image.load(os.path.join(ASSETS_DIR, "Fish02_B.png"))
        if self.type == 2:
            self.pic = pygame.image.load(os.path.join(ASSETS_DIR, "Fish03_A.png"))
            self.pic2 = pygame.image.load(os.path.join(ASSETS_DIR, "Fish03_B.png"))
        if self.type == 3:
            self.pic = pygame.image.load(os.path.join(ASSETS_DIR, "Fish04_A.png"))
            self.pic2 = pygame.image.load(os.path.join(ASSETS_DIR, "Fish04_B.png"))
        # Set enemy speed and size
        self.speed = speed
        self.size = size
        # Create hitbox for collision detection
        self.hitbox = pygame.Rect(self.x, self.y, int(self.size*1.25), self.size)
        # Animation variables for fish swimming
        self.animation_timer_max = 16
        self.animation_timer = self.animation_timer_max
        self.animation_frame = 0

        # Scale fish images to appropriate size
        self.pic = pygame.transform.scale(self.pic, (int(self.size*1.25), self.size))
        self.pic2 = pygame.transform.scale(self.pic2, (int(self.size*1.25), self.size))

        # Flip fish horizontally if moving left
        if self.speed < 0:
            self.pic = pygame.transform.flip(self.pic, True, False)
            self.pic2 = pygame.transform.flip(self.pic2, True, False)

        
    def update(self, screen):
        # Update animation timer
        self.animation_timer -= 1
        if self.animation_timer <= 0:
            self.animation_timer = self.animation_timer_max
            self.animation_frame += 1
            if self.animation_frame > 1:
                self.animation_frame = 0
        # Move enemy horizontally
        self.x += self.speed
        self.hitbox.x += self.speed
        #pygame.draw.rect(screen, (200, 255, 255), self.hitbox)
        # Draw appropriate animation frame
        if self.animation_frame == 0:
            screen.blit(self.pic, (self.x, self.y))
        else:
            screen.blit(self.pic2, (self.x, self.y))
        

                                     
# Start the game
pygame.init()
# Set up game window dimensions
game_width = 1000
game_height = 650
screen = pygame.display.set_mode((game_width, game_height))
clock = pygame.time.Clock()
running = True

# Load background images for animation
background_pic = pygame.image.load(os.path.join(ASSETS_DIR, "Scene_A.png"))
background_pic2 = pygame.image.load(os.path.join(ASSETS_DIR, "Scene_B.png"))
# Load player fish images
player_pic = pygame.image.load(os.path.join(ASSETS_DIR, "Fish05_A.png"))
player_pic2 = pygame.image.load (os.path.join(ASSETS_DIR, "Fish05_B.png"))
player_eating_pic = pygame.image.load(os.path.join(ASSETS_DIR, "Fish05_open.png"))
# Load heart image for lives display
heart_pic = pygame.image.load(os.path.join(ASSETS_DIR, "heart.png")).convert_alpha()
heart_pic = pygame.transform.scale(heart_pic, (40, 40))


# Background animation variables
bg_animation_timer_max = 25
bg_animation_timer = bg_animation_timer_max
bg_animation_frame = 0


# Player starting position and properties
player_starting_x = 480
player_starting_y = 310
player_starting_size = 30
player_x = player_starting_x
player_y = player_starting_y
player_speed = 0.3
player_speed_x = 0
player_speed_y = 0
player_size = player_starting_size
player_facing_left = False
player_hitbox = pygame.Rect(player_x, player_y, int(player_size*1.25), player_size)
player_alive = False
player_alive_count = 3
# Player eating animation timer
player_eating_timer_max = 6
player_eating_timer = 0
# Player swimming animation timer
player_swimming_timer_max = 8
player_swimming_timer = player_swimming_timer_max
player_swimming_frame = 0



# Game score variables
score = -1
score_font = pygame.font.SysFont("default", 30)
score_text = score_font.render("Score: "+str(score), 1, (100, 200, 50))
# Load UI elements
play_button_pic = pygame.image.load(os.path.join(ASSETS_DIR, "BtnPlayIcon.png"))
play_button_x = game_width/2 - play_button_pic.get_width()/2
play_button_y = game_height/2 - play_button_pic.get_height()/2
title_pic = pygame.image.load(os.path.join(ASSETS_DIR, "Title.png"))
title_x = game_width/2 - title_pic.get_width()/2
title_y = play_button_y - 100

# Enemy spawning timer
enemy_timer_max = 15
enemy_timer = enemy_timer_max  

# Lists to manage enemies and bubbles
enemies = []
enemies_to_remove = []

bubbles = []
bubbles_to_remove = []
bubble_timer = 0

# ***************** Loop Land Below *****************
# Everything under 'while running' will be repeated over and over again
while running:
    # Makes the game stop if the player clicks the X or presses esc
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # Handle keyboard input for player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        player_speed_x += player_speed
    if keys[pygame.K_LEFT]:
         player_speed_x -= player_speed
    if keys[pygame.K_DOWN]:
         player_speed_y += player_speed
    if keys[pygame.K_UP]:
         player_speed_y -= player_speed
    if keys[pygame.K_SPACE]:
        player_size += 2  # Cheat code to grow player

    # Apply friction to slow down player movement
    if player_speed_x > 1:
        player_speed_x -= 0.1
    if player_speed_x < -1:
        player_speed_x += 0.1
    if player_speed_y > 1:
        player_speed_y -= 0.1
    if player_speed_y < -1:
        player_speed_y += 0.1
    

    # Update player position
    player_x += player_speed_x
    player_y += player_speed_y

    # Determine player facing direction
    if player_speed_x > 0:
        player_facing_left = False
    else:
        player_facing_left = True

    # Keep player within screen boundaries
    if player_x < 0:
        player_x = 0
        player_speed_x = 0
    if player_x > game_width - player_size*1.25:
        player_x = game_width - player_size*1.25
        player_speed_x = 0
    if player_y < 0:
        player_y = 0
        player_speed_y = 0
    if player_y > game_height - player_size:
        player_y = game_height - player_size
        player_speed_y = 0

    # Do the background animation timer
    bg_animation_timer -= 1
    if bg_animation_timer <= 0:
        bg_animation_frame += 1
        if bg_animation_frame > 1:
            bg_animation_frame = 0
        bg_animation_timer = bg_animation_timer_max

    # Draw appropriate background frame
    if bg_animation_frame == 0:
        screen.blit(background_pic, (0, 0))
    else:
        screen.blit(background_pic2, (0, 0))
        
        

    # Spawn new enemies
    enemy_timer-= 1
    if enemy_timer <= 0:
        # Generate random enemy properties
        new_enemy_y = random.randint(0, game_height)
        new_enemy_speed = random.randint(2, 7)
        new_enemy_size = random.randint(int(player_size/2), player_size*2)
        # Randomly spawn from left or right side
        if random.randint(0, 1) == 0:
            enemies.append(Enemy(-new_enemy_size*2, new_enemy_y, new_enemy_speed, new_enemy_size))
        else:
            enemies.append(Enemy(game_width, new_enemy_y, -new_enemy_speed, new_enemy_size))
        enemy_timer =  enemy_timer_max


    # Remove enemies that are marked for removal
    for enemy in enemies_to_remove:
        enemies.remove(enemy)
    enemies_to_remove = []
        

    # Update and draw all enemies
    for enemy in enemies:
        enemy.update(screen)
        # Remove enemies that go off screen
        if enemy.x < -1000 or enemy.x > game_width+1000:
            enemies_to_remove.append(enemy)
            
    # Create bubble effects behind player
    bubble_timer -= 1
    if bubble_timer <= 0 and player_alive:
        # Create bubble at appropriate position based on player direction
        if player_facing_left:
            bubbles.append(Bubble(player_x, player_y))
        else:
            bubbles.append(Bubble(player_x + player_size*1.25, player_y))
        bubble_timer = random.randint(40, 90)


    # Update and draw all bubbles
    for bubble in bubbles:
        if bubble.on_screen:
            bubble.update(screen)
        else:
            bubbles_to_remove.append(bubble)

    # Remove bubbles that are marked for removal
    for bubble in bubbles_to_remove:
        bubbles.remove(bubble)
    bubbles_to_remove = []

    # Game logic when player is alive
    if player_alive:

        # Update player hitbox position and size
        player_hitbox.x = player_x
        player_hitbox.y = player_y
        player_hitbox.width = int(player_size * 1.25)
        player_hitbox.height = player_size
        
       # pygame.draw.rect(screen, (255, 255, 255), player_hitbox)

        # Check collisions with enemies
        for enemy in enemies:
            if player_hitbox.colliderect(enemy.hitbox):
                # If player is bigger, eat the enemy
                if player_size >= enemy.size:
                    score += enemy.size
                    player_size += 2
                    enemies.remove(enemy)
                    player_eating_timer = player_eating_timer_max
                # If player is smaller, lose a life
                else:
                    player_alive_count -= 1 
                    enemies.remove(enemy)
                    if player_alive_count <= 0:
                        player_alive = False

        # Update player swimming animation
        player_swimming_timer -= 1
        if player_swimming_timer <= 0:
            player_swimming_timer = player_swimming_timer_max
            player_swimming_frame += 1
            if player_swimming_frame > 1:
                player_swimming_frame = 0

        # Draw appropriate player image based on state
        if player_eating_timer > 0:
             player_pic_small = pygame.transform.scale(player_eating_pic, (int(player_size*1.25), player_size))
             player_eating_timer -= 1
        else:
            if player_swimming_frame == 0:
                player_pic_small = pygame.transform.scale(player_pic, (int(player_size*1.25), player_size))
            else:
                player_pic_small = pygame.transform.scale(player_pic2, (int(player_size*1.25), player_size))
        # Flip player image if facing left
        if player_facing_left:
            player_pic_small = pygame.transform.flip(player_pic_small, True, False)
        screen.blit(player_pic_small, (player_x, player_y))

    # Update and display score
    if player_alive:
        score_text = score_font.render("Score: "+str(score), 1, (100, 200, 50))
    else:
         score_text = score_font.render("Final Score: "+str(score), 1, (90, 100, 200))
    if score >= 0:
        screen.blit(score_text, (30, 30))


    # Game over screen logic
    if not player_alive:
        player_alive_count = 3
        # Draw play button and title
        screen.blit(play_button_pic, (play_button_x, play_button_y ))
        screen.blit(title_pic, (title_x, title_y))
        # Check for mouse click on play button
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if pygame.mouse.get_pressed()[0]:
           if mouse_x > play_button_x and mouse_x < play_button_x+play_button_pic.get_width():
               if mouse_y > play_button_y and mouse_y < play_button_y+play_button_pic.get_height():
                   # Reset game state when play button is clicked
                   player_alive = True
                   score = 0
                   player_x = player_starting_x
                   player_y = player_starting_y
                   player_size = player_starting_size
                   player_speed_x = 0
                   player_speed_y = 0
                   # Remove all enemies
                   for enemy in enemies:
                       enemies_to_remove.append(enemy)

    # Display hearts for remaining lives
    heart_spacing = 50  
    for i in range(player_alive_count):
        x = game_width - (i + 1) * heart_spacing  # Place from right to left
        y = 20 
        screen.blit(heart_pic, (x, y))

    # Tell pygame to update the screen
    pygame.display.flip()
    clock.tick(50)
    pygame.display.set_caption("FISH EATING(Eat the Smaller Fish, Move with Arrow Keys, Space for Cheat, You Get 3 Lives) fps: " + str(clock.get_fps()))
