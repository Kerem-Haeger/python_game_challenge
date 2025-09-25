import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE
    pygame.draw.rect(screen, "grey", pygame.Rect(30, 30, 60, 60))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        print("up")
    if keys[pygame.K_s]:
        print("down")
    if keys[pygame.K_a]:
        print("left")
    if keys[pygame.K_d]:
        print("right")
    if keys[pygame.K_ESCAPE]:
        running = False
    if keys[pygame.K_SPACE]:
        print("pause")

    # flip() the display to put your work on screen
    pygame.display.flip()

    dt = clock.tick(60)/1000
    pygame.display.set_caption(str(int(clock.get_fps())))

pygame.quit()
