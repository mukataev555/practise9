import pygame
import datetime
pygame.init()
screen = pygame.display.set_mode((1000, 1000))
clock = pygame.time.Clock()
mickey = pygame.image.load('mickeyclock.jpeg')

center = (400, 400)

def rotate_hand(surf, image, pos, angle):
    rotated_image = pygame.transform.rotate(image, angle)
    new_rect = rotated_image.get_rect(center=pos)
    surf.blit(rotated_image, new_rect)

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    now = datetime.datetime.now()
    seconds = now.second
    minutes = now.minute

    sec_angle = seconds * 60
    min_angle = minutes * 60

    screen.fill((255, 255, 255))
    
    screen.blit(mickey, (0, 0))

    pygame.display.flip()
    clock.tick(60) 

pygame.quit()