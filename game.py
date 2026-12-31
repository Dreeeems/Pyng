import pygame

pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
running = True
dt = 0 

player_pos = pygame.Vector2(screen.get_width() /8, screen.get_height() / 4)
player2_pos = pygame.Vector2(screen.get_width() -160, screen.get_height() / 4)
ball_pos = pygame.Vector2(screen.get_width()/2,screen.get_height()/2)
ball_direction =pygame.Vector2(300,300)




while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        screen.fill("purple")
        

        ball_pos.x -= ball_direction.x*dt
        ball_pos.y -= ball_direction.y*dt
        keys= pygame.key.get_pressed()
        if keys[pygame.K_z]:
            player_pos.y -=300*dt
        if keys[pygame.K_s]:
                player_pos.y +=300*dt
        if keys[pygame.K_UP]:
            player2_pos.y -=300*dt
        if keys[pygame.K_DOWN]:
                player2_pos.y +=300*dt
        
        if ball_pos.x > 1270:
            ball_direction.x = 300
            
        if ball_pos.x < 10 :
                    ball_direction.x = -300
        
        if ball_pos.y <10 :
            ball_direction.y = -300
        if ball_pos.y > 710:
            ball_direction.y = 300
            
        if player_pos.y < 0: 
            player_pos.y = 0
            
        if player_pos.y > 600:
            player_pos.y = 600
            
        if ball_pos.x < player_pos.x+20  and ball_pos.x > player_pos.x and ball_pos.y< player_pos.y+120 and ball_pos.y > player_pos.y :
                     ball_direction.x = -300
                     
        if player2_pos.y < 0: 
            player2_pos.y = 0
            
        if player2_pos.y > 600:
            player2_pos.y = 600
            
        if ball_pos.x > player2_pos.x-10  and ball_pos.x < player2_pos.x and ball_pos.y< player2_pos.y+120 and ball_pos.y > player2_pos.y :
                     ball_direction.x = +300
        
        

        
        pygame.draw.circle(screen,"red",ball_pos,10)
        pygame.draw.rect(screen,"white",(player_pos.x,player_pos.y,10,120))
        pygame.draw.rect(screen,"white",(player2_pos.x,player2_pos.y,10,120))
        pygame.display.flip()
        
        dt =  clock.tick(60) /1000
        
        
pygame.quit()