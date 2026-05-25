import pygame
class DragDetector:
    def __init__(self):
        self.dragging = False

        self.start_pos = None
        self.current_pos = None

    def handle_event(self, event):
        """
        Returns:
            None during drag
            (start_pos, end_pos) when drag completes
        """

        # Start drag
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:  # Right click
                self.dragging = True
                self.start_pos = event.pos
                self.current_pos = event.pos

        # Update drag
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.current_pos = event.pos

        # End drag
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 3 and self.dragging:
                self.dragging = False

                end_pos = event.pos
                result = (self.start_pos, end_pos)

                self.start_pos = None
                self.current_pos = None

                return result

        return None

    def draw(self, screen, color=(255, 255, 255), width=2):
        """
        Optional visual helper
        """
        if self.dragging and self.start_pos and self.current_pos:
            pygame.draw.line(
                screen,
                color,
                self.start_pos,
                self.current_pos,
                width
            )