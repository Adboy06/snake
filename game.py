import pygame
from collections import deque
pygame.init()
screen=pygame.display.set_mode((720,720))
clock=pygame.time.Clock()
running=True
vector2=pygame.math.Vector2
width=screen.get_width()
height=screen.get_height()
cellw=screen.get_width()//8
cellh=screen.get_height()//8
start_x=0
start_y=2*cellh
snake=deque([
    vector2(start_x+i*cellw,start_y)for i in range(2,-1,-1)
])
head=snake[0]
dirn=vector2(cellw,0)


def draw_smiley(surface, head_pos, cell):
    x, y = head_pos.x, head_pos.y

    # Eyes
    eye_radius = cell // 10
    eye_y = y + cell // 3

    left_eye = (x + cell // 3, eye_y)
    right_eye = (x + 2 * cell // 3, eye_y)

    pygame.draw.circle(surface, (0, 0, 0), left_eye, eye_radius)
    pygame.draw.circle(surface, (0, 0, 0), right_eye, eye_radius)

    # Smile (arc)
    smile_rect = pygame.Rect(
        x + cell // 4,
        y + cell // 3,
        cell // 2,
        cell // 2
    )

    pygame.draw.arc(surface, (0, 0, 0), smile_rect, 3.14, 2 * 3.14, 2)


    
def makegrid(screen,width,height,cell):
    for y in range(0,height,cell):
        for x in range(0,width,cell):
            pygame.draw.rect(screen,"red",(x,y,cell,cell))
            pygame.draw.rect(screen,"black",(x,y,cell,cell),2)
def drawsnake():
    for x,y in snake:
        pygame.draw.rect(screen,"green",(x,y,cellh,cellw))
        pygame.draw.rect(screen,"black",(x,y,cellh,cellw),2)
    draw_smiley(screen,head,cellh)



background=pygame.Surface((width,height))
makegrid(background,width,height,cellw)

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_w:
                dirn=vector2(0,-cellh)
            if event.key==pygame.K_a:
                dirn=vector2(-cellw,0)
            if event.key==pygame.K_s:
                dirn=vector2(0,cellh)
            if event.key==pygame.K_d:
                dirn=vector2(cellw,0)    
    screen.blit(background,(0,0))
    head=vector2(snake[0])
    new=head+dirn
    if 0 <= new.x < width and 0 <= new.y < height:
        head=new
        snake.appendleft(head)
        snake.pop()
    drawsnake()
    pygame.display.flip()
    clock.tick(5)
pygame.quit()


