
import pygame

pygame.init()

screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

running = True
dt = 0

player_pos = pygame.Vector2(1280 / 8, 720 / 4)
player2_pos = pygame.Vector2(1280 - 160, 720 / 4)

player_score = 0
player2_score = 0

ball_pos = pygame.Vector2(1280 / 2, 720 / 2)
ball_direction = pygame.Vector2(300, 300)

ball_radius = 10

font = pygame.font.Font(None, 60)
game_over = False

restart = pygame.Rect(540,300,200,70)


bounce_sound = pygame.mixer.Sound("sounds/click.wav")

victory = pygame.mixer.Sound("sounds/victory.wav")

music = pygame.mixer.music.load("sounds/game.mp3")
pygame.mixer.music.play(-1)
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_over and restart.collidepoint(event.pos):
                game_over = False
                player_score = 0
                player2_score = 0
                
                player_pos = pygame.Vector2(1280 / 8, 720 / 4)
                player2_pos = pygame.Vector2(1280 - 160, 720 / 4)

                ball_pos = pygame.Vector2(640, 360)
                ball_direction = pygame.Vector2(300, 300)
                  
    if not game_over:
        screen.fill("black")
        ball_pos.x += ball_direction.x * dt
        ball_pos.y += ball_direction.y * dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_z]:
            player_pos.y -= 300 * dt

        if keys[pygame.K_s]:
            player_pos.y += 300 * dt

        if keys[pygame.K_UP]:
            player2_pos.y -= 300 * dt

        if keys[pygame.K_DOWN]:
            player2_pos.y += 300 * dt

        player_pos.y = max(0, min(player_pos.y, 600))
        player2_pos.y = max(0, min(player2_pos.y, 600))

        if ball_pos.y - ball_radius <= 0:
            ball_direction.y = abs(ball_direction.y)
            ball_pos.y = ball_radius
            bounce_sound.play()

        if ball_pos.y + ball_radius >= 720:
            ball_direction.y = -abs(ball_direction.y)
            ball_pos.y = 720 - ball_radius
            bounce_sound.play()

        if ball_pos.x > 1280 + ball_radius:
            player_score += 1
            ball_pos = pygame.Vector2(640, 360)
            ball_direction = pygame.Vector2(300, 300)
        if ball_pos.x < -ball_radius:
            player2_score += 1
            ball_pos = pygame.Vector2(640, 360)
            ball_direction = pygame.Vector2(-300, -300)

        if (ball_pos.x - ball_radius <= player_pos.x + 10
            and ball_pos.x + ball_radius >= player_pos.x
            and ball_pos.y + ball_radius >= player_pos.y
            and ball_pos.y - ball_radius <= player_pos.y + 120):
            bounce_sound.play()
            if ball_direction.x < 0:
                ball_direction.x = abs(ball_direction.x)
                ball_pos.x = player_pos.x + 10 + ball_radius
                
                

        if (ball_pos.x + ball_radius >= player2_pos.x
            and ball_pos.x - ball_radius <= player2_pos.x + 10
            and ball_pos.y + ball_radius >= player2_pos.y
            and ball_pos.y - ball_radius <= player2_pos.y + 120):
            bounce_sound.play()
            if ball_direction.x > 0:
                ball_direction.x = -abs(ball_direction.x)
                ball_pos.x = player2_pos.x - ball_radius
                
        if player_score >= 10 or player2_score >= 10:
            victory.play()
            game_over = True
            
            
        score = font.render(f"Score : {player_score}", True, "white")
        score2 = font.render(f"Score : {player2_score}", True, "white")
        screen.blit(score, (50, 20))
        screen.blit(score2, (1000, 20))

        pygame.draw.circle(screen, "red", ball_pos, ball_radius)

        pygame.draw.rect(
            screen, "white",
            (player_pos.x, player_pos.y, 10, 120)
        )

        pygame.draw.rect(
            screen, "white",
            (player2_pos.x, player2_pos.y, 10, 120)
        )

        pygame.display.flip()

    
    else:
        screen.fill("black")

        if player_score >= 10:
            winner = font.render("Player 1 wins!", True, "white")
        else:
            winner = font.render("Player 2 wins!", True, "white")

        screen.blit(winner, (440, 180))

        pygame.draw.rect(screen, "green", restart)

        restart_text = font.render("Restart", True, "white")
        screen.blit(restart_text, (restart.x + 15, restart.y + 10))
    dt = clock.tick(60) / 1000
    pygame.display.flip()
pygame.quit()