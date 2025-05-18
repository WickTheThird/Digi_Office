import pygame
import sys
import os

from main_screen import MainScreenUI

def main():
    pygame.init()

    screen_width = 800
    screen_height = 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Digital Office")

    icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                            "res", "main_page.png")
    if os.path.exists(icon_path):
        icon = pygame.image.load(icon_path)
        pygame.display.set_icon(icon)

    main_screen = MainScreenUI(screen, screen_width, screen_height)

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                main_screen.handle_event(event)
        main_screen.draw()

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
