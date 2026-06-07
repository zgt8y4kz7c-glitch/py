import pygame
if 1 == 1:
    def main():
        pygame.init()
        WIDTH, HEIGHT = 400, 300
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Table Tennis")
        clock = pygame.time.Clock()
        ball_pos = [WIDTH // 2, HEIGHT // 2]
        ball_vel = [3, 3]
        ball_color = (255, 0, 0)
        ball_radius = 10
        paddle_width = 10
        paddle_height = 70
        left_paddle = pygame.Rect(30, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
        right_paddle = pygame.Rect(WIDTH - 40, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
        paddle_speed = 5
        score_left = 0
        score_right = 0
        font = pygame.font.Font(None, 36)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    score_left = 0
                    score_right = 0
                    ball_pos = [WIDTH // 2, HEIGHT // 2]
                    ball_vel = [3, 3]
                    ball_color = (255, 0, 0)
                    left_paddle.y = HEIGHT // 2 - paddle_height // 2
                    right_paddle.y = HEIGHT // 2 - paddle_height // 2

            keys = pygame.key.get_pressed()
            if keys[pygame.K_w] and left_paddle.top > 0:
                left_paddle.y -= paddle_speed
            if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
                left_paddle.y += paddle_speed
            if keys[pygame.K_UP] and right_paddle.top > 0:
                right_paddle.y -= paddle_speed
            if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
                right_paddle.y += paddle_speed

            ball_pos[0] += ball_vel[0]
            ball_pos[1] += ball_vel[1]

            if ball_pos[1] - ball_radius <= 0 or ball_pos[1] + ball_radius >= HEIGHT:
                ball_vel[1] = -ball_vel[1]

            ball_rect = pygame.Rect(ball_pos[0] - ball_radius, ball_pos[1] - ball_radius, ball_radius * 2, ball_radius * 2)
            if ball_rect.colliderect(left_paddle):
                ball_vel[0] = -ball_vel[0]
                ball_color = (0, 255, 0)
            if ball_rect.colliderect(right_paddle):
                ball_vel[0] = -ball_vel[0]
                ball_color = (255, 165, 0)

            if ball_pos[0] < 0:
                score_right += 1
                ball_pos = [WIDTH // 2, HEIGHT // 2]
                ball_vel = [3, 3]
            elif ball_pos[0] > WIDTH:
                score_left += 1
                ball_pos = [WIDTH // 2, HEIGHT // 2]
                ball_vel = [-3, 3]

            screen.fill((255, 255, 255))
            # Draw center line
            for y in range(0, HEIGHT, 20):
                pygame.draw.rect(screen, (200, 200, 200), (WIDTH // 2 - 2, y, 4, 10))
            pygame.draw.circle(screen, ball_color, ball_pos, ball_radius)
            pygame.draw.rect(screen, (0, 0, 255), left_paddle)
            pygame.draw.rect(screen, (0, 0, 255), right_paddle)
            score_text = font.render(f"{score_left}   {score_right}", True, (0, 0, 0))
            screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 10))

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

if __name__ == "__main__":
    main()