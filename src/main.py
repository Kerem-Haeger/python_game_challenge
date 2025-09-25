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

    # Floor
    floor_y = constants.SCREEN_HEIGHT - constants.FLOOR_H
    floor = pygame.Rect(0, floor_y, constants.SCREEN_WIDTH, constants.FLOOR_H)

    grounded = False
    jump_held = False
    coyote_timer = 0
    jump_buffer_timer = 0

    while running:
        # poll for events
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    jump_held = True
                    jump_buffer_timer = constants.JUMP_BUFFER
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    jump_held = False
                    if player_vel.y < 0:
                        player_vel.y *= 0.5
            if event.type == pygame.QUIT:
                running = False

        # clear screen
        screen.fill("purple")

        # Floor
        pygame.draw.rect(screen, "brown", floor)

        speed = 300
        player_vel.x = 0  # reset each frame

        # input handling
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            player_vel.x -= speed
        if keys[pygame.K_d]:
            player_vel.x += speed
        if keys[pygame.K_ESCAPE]:
            running = False
        # if keys[pygame.K_SPACE]:
        #     print("pause")

        player_vel.y += constants.GRAVITY * dt  # gravity

        # apply velocity to position
        player_pos += player_vel * dt

        # update rect to new position
        player_rect.topleft = (player_pos.x, player_pos.y)

        # Floor collision
        if player_vel.y >= 0 and player_rect.colliderect(floor):
            grounded = True
            player_pos.y = floor.top - player_height
            player_vel.y = 0
        else:
            grounded = False

        # Coyote time
        if grounded:
            coyote_timer = constants.COYOTE_TIME
        else:
            coyote_timer = max(0, coyote_timer - dt)

        jump_buffer_timer = max(0, jump_buffer_timer - dt)

        # Jumping
        if coyote_timer > 0 and jump_buffer_timer > 0:
            player_vel.y = -constants.JUMP_SPEED
            grounded = False
            jump_buffer_timer = 0

        player_rect.topleft = (player_pos.x, player_pos.y)
        pygame.draw.rect(screen, "grey", player_rect)

        # update display
        pygame.display.flip()

        dt = clock.tick(60)/1000
        pygame.display.set_caption(str(int(clock.get_fps())))

    pygame.quit()


if __name__ == "__main__":
    main()
