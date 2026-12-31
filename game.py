import pygame

pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
running = True
dt = 0 

player_pos = pygame.Vector2(screen.get_width() /8, screen.get_height() / 4)

while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        screen.fill("purple")
        
        pygame.draw.rect(screen,"white",(player_pos.x,player_pos.y,10,120))
        
        keys= pygame.key.get_pressed()
        if keys[pygame.K_z]:
            player_pos.y -=300*dt
        if keys[pygame.K_s]:
                player_pos.y +=300*dt
        
        pygame.display.flip()
        
        dt =  clock.tick(60) /1000
        
        
pygame.quit()