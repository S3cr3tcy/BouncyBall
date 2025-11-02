import pygame
import pymunk
import pymunk.pygame_util

pygame.init()

WIDTH=800
HEIGHT=600
FPS=60
PI=3.141592654
clock=pygame.time.Clock()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Bouncy Ball')

draw_options=pymunk.pygame_util.DrawOptions(screen)
space=pymunk.Space()
space.gravity = (0,981)

ball_body = pymunk.Body(1, pymunk.moment_for_circle(1,0,20))
ball_body.position = (WIDTH/2,HEIGHT/2)
ball_shape=pymunk.Circle(ball_body, 20)
ball_shape.elasticity = 0.5
space.add(ball_body, ball_shape)

plank_body=pymunk.Body(body_type=pymunk.Body.KINEMATIC)
plank_body.position=(WIDTH/2,400)
plank_shape=pymunk.Segment(plank_body,(-150,0),(150,0),10)
plank_shape.friction=0.9
plank_shape.body.angle=0
space.add(plank_body,plank_shape)

score=0
framecount=0
gamelose_check=False

font=pygame.font.SysFont('Arial', 20)
font2=pygame.font.SysFont("Arial",60)

gameover=font2.render("GAME OVER", True, "red")
gameover_rect=gameover.get_rect(center=(WIDTH/2,HEIGHT/2))

gameloop=True

while gameloop:
    screen.fill("black")
    space.step(1/60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameloop=False
        if event.type == pygame.KEYDOWN:
            if plank_shape.body.angle > -PI/2:
                if event.key == pygame.K_LEFT:
                    plank_shape.body.angle-=PI/16
            if plank_shape.body.angle < PI/2:
                if event.key == pygame.K_RIGHT:
                    plank_shape.body.angle+=PI/16

    framecount+=1
    score=framecount//60

    scoretext=font.render("Score:"+str(score), True, "white")
    text_surface=scoretext.get_rect()
    text_surface.topleft=(30,30)
    screen.blit(scoretext,text_surface)
    space.debug_draw(draw_options)
    clock.tick(FPS)
    pygame.display.flip()

    if gamelose_check==True:
        screen.blit(gameover,gameover_rect)
        pygame.display.update()
        pygame.time.delay(1500)
        gameloop=False

    if ball_body.position.y>HEIGHT:
        gamelose_check=True
    
pygame.quit()