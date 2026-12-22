import pygame
import random

pygame.init()

def main():
  screen_width = 600
  screen_height = 600
  Gravity = 0
  jump_height = -7

  screen = pygame.display.set_mode((screen_width, screen_height))
  pygame.display.set_caption('YOLO window')

  clock = pygame.time.Clock()

  pipe_width = 80
  pipe_gap = 200
  pipe_speed = 7

  pipes = []   # list to store pipe pairs

  def create_pipe():
    hole_y = random.randint(100, screen_height - 100 - pipe_gap)   # random hole position
    top_rect = pygame.Rect(screen_width, 0, pipe_width, hole_y)    # top pipe
    bottom_rect = pygame.Rect(screen_width, hole_y + pipe_gap, pipe_width, screen_height - (hole_y + pipe_gap))   # bottom pipe
    return top_rect, bottom_rect




  pipes.append(create_pipe())   # add first pipe


  square_rect = pygame.Rect(80, 300, 50, 50)

  running = True
  while running:

    screen.fill('light blue')
    pygame.draw.circle(screen, 'red', square_rect.center, square_rect.width // 2 )

    for top_rect, bottom_rect in pipes:
      if square_rect.colliderect(top_rect) or square_rect.colliderect(bottom_rect) or square_rect.y > screen_height or square_rect.y < 0:
        print('COLLISION DETECTED!')
        main()

      else:
        print('I AM FLAPPING!!')




    for pipe in pipes:
      pipe[0].x -= pipe_speed   # move top pipe left
      pipe[1].x -= pipe_speed   # move bottom pipe left
      pygame.draw.rect(screen, 'green', pipe[0])
      pygame.draw.rect(screen, 'green', pipe[1])

    # add new pipe when last one moves left enough
    if pipes[-1][0].x < screen_width - 300:
      pipes.append(create_pipe())

    # remove pipe if it goes off screen
    if pipes[0][0].right < 0:
      pipes.pop(0)

    # 1. Event loop ONLY handles window events (like closing)
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False
        pygame.quit()

    # 2. MOVE THIS OUTSIDE THE FOR LOOP (Align with 'for' and 'screen.fill')
    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE]:
      Gravity = jump_height


    Gravity += 0.4
    square_rect.y += Gravity


    
    pygame.display.update()
    clock.tick(60)


main()


  # End Of Code
