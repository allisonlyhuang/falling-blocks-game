import pygame
from columnsgame import ColumnsGame

### GLOBAL VARIABLES FOR COLORS ###

RED = "S"
ORANGE = "T"
YELLOW = "U"
GREEN = "V"
BLUE = "X"
PURPLE = "Y"
PINK = "Z"

COLORS = {
    "WHITE": (255, 255, 255),
    "BLACK": (0, 0, 0),
    "RED": (255, 0, 0),
    "ORANGE": (255, 128, 0),
    "YELLOW": (255, 255, 0),
    "GREEN": (0, 255, 0),
    "BLUE": (0, 128, 255),
    "PURPLE": (127, 0, 255),
    "PINK": (255, 0, 255),
    "GRAY": (192, 192, 192)
}


'''CLASS FOR DISPLAYING THE GAME'''
class ColumnsDisplay:
    def __init__(self):
        self._running = True
        self._gamestate = ColumnsGame()


    def run(self) -> None:
        pygame.init()
        pygame.font.init()

        self._resize_surface((600, 600))

        clock = pygame.time.Clock()

        # Calls a timed event - if there's no input, the faller moves down automatically
        pygame.time.set_timer(pygame.USEREVENT, 500)

        while self._running:
            if self._gamestate._gamerunning == False:
                self._end_game()
            self._handle_events()
            self._redraw()

            clock.tick(500)
        
        pygame.quit()

    
    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._end_game()
            elif event.type == pygame.VIDEORESIZE:
                self._resize_surface(event.size)
            elif event.type == pygame.KEYDOWN:  # Handle keyboard input
                if event.key == pygame.K_SPACE:
                    self._gamestate.handle_keyboard_input("R")
                elif event.key == pygame.K_LEFT:
                    self._gamestate.handle_keyboard_input("<")
                elif event.key == pygame.K_RIGHT:
                    self._gamestate.handle_keyboard_input(">")
            elif event.type == pygame.USEREVENT:  # Timed event
                self._gamestate.handle_keyboard_input("")  # Moves faller down



    def _resize_surface(self, size: tuple[int, int]) -> None:
        pygame.display.set_mode(size, pygame.RESIZABLE)


    def _end_game(self) -> None:
        self._running = False


    def _redraw(self) -> None:
        surface = pygame.display.get_surface()

        # Set Window Name
        pygame.display.set_caption('Columns Game')

        # Fill window with black color
        surface.fill(pygame.Color(COLORS["BLACK"]))

        # Calls Draw Gameboard Function
        self._draw_gameboard(surface)

        pygame.display.flip()


    def _draw_gameboard(self, surface: pygame.surface.Surface) -> None:
        '''Function displays the gameboard state and score
           Returns Nothing'''
        width, height = surface.get_size()
        block_size = height / 15

        grid_width = 6 * block_size
        grid_height = 13 * block_size
        
        # Find the top-left corner of the grid to center it
        start_x = (width - grid_width) // 2
        start_y = (height - grid_height) // 2

        # Displays the gameboard with a gray border
        pygame.draw.rect(surface, COLORS["BLACK"], pygame.Rect(start_x, start_y, grid_width, grid_height))
        pygame.draw.rect(surface, COLORS["GRAY"], pygame.Rect(start_x - 2, start_y - 2, grid_width + 4, grid_height + 4), 2)

        # Displays the score in a box
        rect = pygame.Rect(start_x + grid_width + 4 + 10, start_y, grid_width / 2 + 10, 40)
        pygame.draw.rect(surface, COLORS["GRAY"], rect, 2)
        font = pygame.font.Font('8514OEM.FON', int(block_size))

        text = font.render(f'SCORE: {self._gamestate._score}', True, COLORS["GRAY"])
        textRect = text.get_rect()
        textRect.center = rect.center
        surface.blit(text, textRect)

        # Draws the grid using rectangles
        for row in range(13):
            for col in range(6):
                rect_x = start_x + (col) * block_size
                rect_y = start_y + (row) * block_size

                rect = pygame.Rect(rect_x, rect_y, block_size, block_size)
                rect_state = self._find_color(row, col)
                pygame.draw.rect(surface, rect_state[0], rect, 0, 5)
                pygame.draw.rect(surface, rect_state[1], rect, 2, 5)


    def _find_color(self, row: int, col: int) -> list[tuple[int, int, int], list[tuple[int, int, int]]]:
        '''Function returns the color and border of a rectangle on the grid based on the cell's value and current state
           Returns a list of tuples (RBG values)'''
        rect_colors = []

        # Cell Color depends on Jewel Color - if no jewel, cell is black
        fill_value = self._gamestate._gameboard[row+3][col][1:2]
        if fill_value in [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, PINK]:
            if fill_value == RED:
                rect_colors.append(COLORS["RED"])
            elif fill_value == ORANGE:
                rect_colors.append(COLORS["ORANGE"])
            elif fill_value == YELLOW:
                rect_colors.append(COLORS["YELLOW"])
            elif fill_value == GREEN:
                rect_colors.append(COLORS["GREEN"])
            elif fill_value == BLUE:
                rect_colors.append(COLORS["BLUE"])
            elif fill_value == PURPLE:
                rect_colors.append(COLORS["PURPLE"])
            elif fill_value == PINK:
                rect_colors.append(COLORS["PINK"])
        else:
            rect_colors.append(COLORS["BLACK"])
        
        # Border Color depends on Cell State - Freezing, Popping, Falling, etc
        border_value = self._gamestate._gameboard[row+3][col][0:1]
        if border_value == '|':
            rect_colors.append(COLORS["WHITE"])
        elif border_value == '*':
            rect_colors.append(COLORS["BLACK"])
            rect_colors[0] = (
                int(rect_colors[0][0] * 0.5),
                int(rect_colors[0][1] * 0.5),
                int(rect_colors[0][2] * 0.5)
                            ) # Grayscale To Do Pop Animation
        else:
            rect_colors.append(COLORS["BLACK"])

        # Returns the list [fill color, border color]
        return rect_colors


if __name__ == '__main__':
    ColumnsDisplay().run()