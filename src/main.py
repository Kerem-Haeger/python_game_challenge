import pygame
import constants


def main():
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    player_pos = pygame.Vector2(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    player_vel = pygame.Vector2(0, 0)
    player_width = 20
    player_height = 50
    player_rect = pygame.Rect(player_pos.x, player_pos.y, player_width, player_height)

    while running:
        # poll for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # clear screen
        screen.fill("purple")

        # render
        player_rect.topleft = (player_pos.x, player_pos.y)
        pygame.draw.rect(screen, "grey", player_rect)

        speed = 300
        player_vel.x = 0  # reset each frame
        player_vel.y = 0
        # input handling
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player_vel.y -= speed
        if keys[pygame.K_s]:
            player_vel.y += speed
        if keys[pygame.K_a]:
            player_vel.x -= speed
        if keys[pygame.K_d]:
            player_vel.x += speed
        if keys[pygame.K_ESCAPE]:
            running = False
        if keys[pygame.K_SPACE]:
            print("pause")

        # apply velocity to position
        player_pos += player_vel * dt

        # update rect to new position
        player_rect.topleft = (player_pos.x, player_pos.y)
        pygame.draw.rect(screen, "grey", player_rect)

        # update display
        pygame.display.flip()

        dt = clock.tick(60)/1000
        pygame.display.set_caption(str(int(clock.get_fps())))

    pygame.quit()


if __name__ == "__main__":
    main()
