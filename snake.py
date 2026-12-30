import pygame,sys,random

pygame.init()

pygame.mixer.init()

food_sound = pygame.mixer.Sound("music_food.mp3")
gameover_sound = pygame.mixer.Sound("music_gameover.mp3")
move_sound = pygame.mixer.Sound("music_move.mp3")

food_sound.set_volume(0.6)
gameover_sound.set_volume(0.3)
move_sound.set_volume(0.5)

bg1 = (170, 215, 81)
bg2 = (162, 209, 73)
speed=10
cell_size = 40
cell_num = 16
screen = pygame.display.set_mode((cell_num * cell_size, cell_num * cell_size))
clock = pygame.time.Clock()

head_img = pygame.image.load("head.png").convert_alpha()
head_img = pygame.transform.scale(head_img, (40, 40))
def draw_board():
    for row in range(cell_num):
        for col in range(cell_num):
            color = bg1 if (row + col) % 2 == 0 else bg2

            rect = pygame.Rect(
                col * cell_size,
                row * cell_size,
                cell_size,
                cell_size
            )

            pygame.draw.rect(screen, color, rect)
def fruit():
    fruit_x = random.randint(0, cell_num - 1)
    fruit_y = random.randint(0, cell_num - 1)
    if [fruit_x, fruit_y] in snake_body:
        return fruit()
    return fruit_x, fruit_y

def draw_fruit(fruit_x, fruit_y):
    fruit_rect = pygame.Rect(fruit_x * cell_size, fruit_y * cell_size, cell_size, cell_size)
    pygame.draw.rect(screen, pygame.Color('red'), fruit_rect)
def draw_snake(snake_body):
    for i, block in enumerate(snake_body):
        if i == 0:

            if direction == [1, 0]:
                rotated_head = head_img

            elif direction == [0, -1]:
                rotated_head = pygame.transform.rotate(head_img, 90)

            elif direction == [-1, 0]:
                rotated_head = pygame.transform.rotate(head_img, 180)

            elif direction == [0, 1]:
                rotated_head = pygame.transform.rotate(head_img, 270)

            head_rect = rotated_head.get_rect(
                center=(
                    block[0] * cell_size + cell_size // 2,
                    block[1] * cell_size + cell_size // 2
                )
            )

            screen.blit(rotated_head, head_rect)

        else:
            block_rect = pygame.Rect(
                block[0] * cell_size,
                block[1] * cell_size,
                cell_size,
                cell_size
            )
            pygame.draw.rect(screen, pygame.Color('blue'), block_rect)
def check_game_over(snake_body):
    head = snake_body[0]

    if head[0] < 0 or head[0] >= cell_num:
        return True
    if head[1] < 0 or head[1] >= cell_num:
        return True

    if head in snake_body[1:]:
        return True

    return False
def show_score():
    font = pygame.font.Font(None, 35)
    score_surface = font.render(f"Score: {score}", True, "white")
    score_rect = score_surface.get_rect(topright=(620, 10))
    screen.blit(score_surface, score_rect)
game_over = False
fruit_pos = (10,5)
snake_body = [[5, 5], [4, 5], [3, 5]]
direction = [1, 0]
score=0
print(score)
while True:
    clock.tick(speed)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_r:
                game_over = False
                fruit_pos = fruit()
                snake_body = [[5, 5], [4, 5], [3, 5]]
                direction = [1, 0]
                score = 0

            elif not game_over:
                if event.key == pygame.K_UP and direction != [0, 1]:
                    direction = [0, -1]
                    move_sound.play()
                elif event.key == pygame.K_DOWN and direction != [0, -1]:
                    direction = [0, 1]
                    move_sound.play()
                elif event.key == pygame.K_LEFT and direction != [1, 0]:
                    direction = [-1, 0]
                    move_sound.play()
                elif event.key == pygame.K_RIGHT and direction != [-1, 0]:
                    direction = [1, 0]
                    move_sound.play()

    if not game_over:
        new_head = [
            snake_body[0][0] + direction[0],
            snake_body[0][1] + direction[1]
        ]

        snake_body.insert(0, new_head)

        if snake_body[0] == list(fruit_pos):
            fruit_pos = fruit()
            snake_body.append(snake_body[-1])
            score += 1
            food_sound.play()
            print(score)
        else:
            snake_body.pop()

        game_over = check_game_over(snake_body)

    draw_board()
    draw_fruit(fruit_pos[0], fruit_pos[1])
    draw_snake(snake_body)
    show_score()
    if game_over:
        gameover_sound.play()
        font = pygame.font.Font(None, 60)
        text = font.render("GAME OVER", True, "red")
        screen.blit(text, text.get_rect(center=(320, 280)))

        font = pygame.font.Font(None, 35)
        restart = font.render("Press R to Restart", True, "black")
        screen.blit(restart, restart.get_rect(center=(320, 350)))

    pygame.display.update()