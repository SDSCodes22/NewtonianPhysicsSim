# Below code written by ChatGPT. 
import pygame

class InputBox:
    def __init__(self, screen, font=None, width=400, height=50):
        self.screen = screen
        self.font = font or pygame.font.Font(None, 36)

        self.width = width
        self.height = height

        self.text = ""
        self.active = False

        self.bg_color = (40, 40, 40)
        self.text_color = (255, 255, 255)
        self.box_color = (70, 70, 70)

    def _draw(self, prompt):
        self.screen.fill(self.bg_color)

        # Prompt text
        prompt_surface = self.font.render(prompt, True, (200, 200, 200))
        self.screen.blit(prompt_surface, (20, 20))

        # Input box
        box_rect = pygame.Rect(20, 80, self.width, self.height)
        pygame.draw.rect(self.screen, self.box_color, box_rect, border_radius=6)

        # Input text
        text_surface = self.font.render(self.text, True, self.text_color)
        self.screen.blit(text_surface, (30, 90))

        pygame.display.flip()

    def get_input(self, prompt, callback):
        """
        Blocks main loop, collects input, then calls callback(result)
        """
        self.text = ""
        self.active = True

        clock = pygame.time.Clock()

        while self.active:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        self.active = False
                        callback(self.text)

                    elif event.key == pygame.K_BACKSPACE:
                        self.text = self.text[:-1]

                    else:
                        # Only add printable characters
                        if event.unicode.isprintable():
                            self.text += event.unicode

            self._draw(prompt)
            clock.tick(60)