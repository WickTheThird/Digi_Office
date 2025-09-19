import os
import sys
import pygame
from main_screen import MainScreenUI

def main():
    pygame.init()

    SCREEN_WIDTH = 1200
    SCREEN_HEIGHT = 800
    FPS = 60

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Digital Office - Real-time Workspace")
    clock = pygame.time.Clock()

    main_ui = MainScreenUI(screen, SCREEN_WIDTH, SCREEN_HEIGHT)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                main_ui.handle_event(event)

        screen.fill((0, 0, 0))
        main_ui.draw()

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
