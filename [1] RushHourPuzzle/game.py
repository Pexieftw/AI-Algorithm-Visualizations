from node import Node
from rushHourPuzzle import RushHourPuzzle
from search import Search

from copy import deepcopy
import pygame
import sys

# Constants
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
GRID_SIZE = 100
GRID_ROWS = 6
GRID_COLS = 6

# Define colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)


class Game():
    def __init__(self, name, node, step):
        self.name = name
        self.node = node
        self.step = step

    def getBoard(self, state, path, index):
        current_move = path[index]
        target_car = current_move.split(":")[0]
        direction = current_move.split(":")[1]

        vehicle = [
            element for element in state.state.vehicles if element['id'] == target_car][0]
        vehicle_index = state.state.vehicles.index(vehicle)
        if (direction == "U"):
            state.state.vehicles[vehicle_index]["y"] = vehicle["y"]-1
        elif (direction == "D"):
            state.state.vehicles[vehicle_index]["y"] = vehicle["y"]+1
        elif (direction == "L"):
            state.state.vehicles[vehicle_index]["x"] = vehicle["x"]-1
        elif (direction == "R"):
            state.state.vehicles[vehicle_index]["x"] = vehicle["x"]+1

        return deepcopy(state.state.vehicles)

    def getBoards(self, state, path):
        boards = []
        for i in range(len(path)):
            boards.append(self.getBoard(state, path, i))

        return boards

    def createSimulation(self, state):
        # Initialize Pygame
        pygame.init()

        # Image Assets
        font_28 = pygame.font.Font("./Font/Roboto-Regular.ttf", 28)
        font_20 = pygame.font.Font("./Font/Roboto-Regular.ttf", 20)
        red_car_asset = pygame.image.load('./Images/redCar.png')
        other_car_asset_2x1 = pygame.image.load('./Images/otherCar.png')
        other_car_asset_3x1 = pygame.image.load('./Images/otherCar3x1.png')
        wall_asset = pygame.image.load('./Images/wall.png')
        rush_hour_logo = pygame.image.load('./Images/rushHourLogo.png')

        first_button = pygame.image.load('./Images/first.png')
        backward_button = pygame.image.load('./Images/backward.png')
        pause_button = pygame.image.load('./Images/pause.png')
        resume_button = pygame.image.load('./Images/resume.png')
        forward_button = pygame.image.load('./Images/forward.png')
        last_button = pygame.image.load('./Images/last.png')
        hover_button = pygame.image.load('./Images/hover.png')

        # Sound
        sound = pygame.mixer.Sound("./Sounds/normal-hitnormal.ogg")
        pygame.mixer.init()
        pygame.mixer.set_num_channels(1)

        # Pygame setup
        window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Rush Hour Puzzle")

        # Vehicle size and spacing
        vehicle_width = GRID_SIZE
        vehicle_height = GRID_SIZE
        spacing = 50
        car_spacing = 8

        # Buttons
        square1 = pygame.Rect(0.3 * spacing + 0 * spacing, WINDOW_HEIGHT /
                              2 - spacing/2, spacing, spacing)
        square2 = pygame.Rect(0.3 * spacing + 1 * 1.2 * spacing, WINDOW_HEIGHT/2 -
                              spacing/2, spacing, spacing)
        square3 = pygame.Rect(0.3 * spacing + 2 * 1.2 * spacing, WINDOW_HEIGHT/2 -
                              spacing/2, spacing, spacing)
        square4 = pygame.Rect(0.3 * spacing + 3 * 1.2 * spacing, WINDOW_HEIGHT/2 -
                              spacing/2, spacing, spacing)
        square5 = pygame.Rect(0.3 * spacing + 4 * 1.2 * spacing, WINDOW_HEIGHT/2 -
                              spacing/2, spacing, spacing)

        square_hover = pygame.Rect(0, 0, 0, 0)

        squares = [square1, square2, square3, square4, square5]

        # Game loop
        clock = pygame.time.Clock()

        index = 0
        pause = True

        path = self.node.getSolution()[1:]
        boards = self.getBoards(state, path)
        state.state.vehicles = boards[0]
        state.state.setBoard()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    if square1.collidepoint(x, y):
                        if index != 0:
                            index = 0
                            sound.play()
                            state.state.vehicles = boards[index]
                            state.state.setBoard()

                    elif square2.collidepoint(x, y):
                        if index > 0:
                            index -= 1
                            sound.play()
                            state.state.vehicles = boards[index]
                            state.state.setBoard()

                    elif square3.collidepoint(x, y):
                        pause = not pause

                    elif square4.collidepoint(x, y):
                        if index < len(path) - 1:
                            index += 1
                            sound.play()
                            state.state.vehicles = boards[index]
                            state.state.setBoard()

                    elif square5.collidepoint(x, y):
                        if index != len(path) - 1:
                            index = len(path) - 1
                            sound.play()
                            state.state.vehicles = boards[index]
                            state.state.setBoard()

            mouse_pos_x, mouse_pos_y = pygame.mouse.get_pos()
            if any(button.collidepoint(mouse_pos_x, mouse_pos_y)
                   for button in squares):
                for button in squares:
                    if (button.collidepoint(mouse_pos_x, mouse_pos_y)):
                        square_hover = pygame.Rect(
                            button.x, button.y, button.w, button.h)
            else:
                square_hover = pygame.Rect(0, 0, 0, 0)

            # Change States
            if (not pause and index < len(path) - 1):
                index += 1
                sound.play()
                state.state.vehicles = boards[index]
                state.state.setBoard()

            # Clear the window
            window.fill((83, 52, 84))

            # Grid
            pygame.draw.rect(window, (57, 34, 57), (WINDOW_WIDTH - WINDOW_HEIGHT +
                             spacing / 2, spacing / 2, WINDOW_HEIGHT - spacing, WINDOW_HEIGHT - spacing))
            pygame.draw.rect(window, (83, 52, 84), (WINDOW_WIDTH - WINDOW_HEIGHT + spacing,
                             spacing, WINDOW_HEIGHT - 2 * spacing, WINDOW_HEIGHT - 2 * spacing))
            pygame.draw.rect(window, (83, 52, 84), (WINDOW_WIDTH -
                             spacing, spacing + 2 * GRID_SIZE, spacing, GRID_SIZE))

            # Buttons
            window.blit(first_button, (square1.x, square1.y))
            window.blit(backward_button, (square2.x, square2.y))
            window.blit(resume_button if pause else pause_button,
                        (square3.x, square3.y))
            window.blit(forward_button, (square4.x, square4.y))
            window.blit(last_button, (square5.x, square5.y))

            if square_hover.x != 0 and square_hover.y != 0:
                window.blit(hover_button, (square_hover.x, square_hover.y))

            # Logo
            original_width, original_height = rush_hour_logo.get_size()
            aspect_ratio = original_height / original_width
            resized_logo = pygame.transform.scale(rush_hour_logo, (int(
                WINDOW_WIDTH-WINDOW_HEIGHT-spacing/2), int((WINDOW_WIDTH-WINDOW_HEIGHT-spacing/2)*aspect_ratio)))
            window.blit(resized_logo, (spacing/2, spacing/2))

            # Text

            text_surface = font_28.render(
                f"Simulation Control", True, (255, 255, 255))
            text_rect = text_surface.get_rect()
            text_rect.center = ((WINDOW_WIDTH-WINDOW_HEIGHT) /
                                2 + spacing/4, WINDOW_HEIGHT/2 - spacing)
            window.blit(text_surface, text_rect)

            text_surface = font_20.render(
                f"Algorithm: '{self.name}'", True, (255, 255, 255))
            text_rect = text_surface.get_rect()
            text_rect.center = ((WINDOW_WIDTH-WINDOW_HEIGHT) /
                                2, WINDOW_HEIGHT - 9/4 * spacing)
            window.blit(text_surface, text_rect)

            text_surface = font_20.render(
                f"Total Steps: {self.step}", True, (255, 255, 255))
            text_rect = text_surface.get_rect()
            text_rect.center = ((WINDOW_WIDTH-WINDOW_HEIGHT) /
                                2, WINDOW_HEIGHT - 6/4 * spacing)
            window.blit(text_surface, text_rect)

            text_surface = font_20.render(
                f"Current Iteration: {index if index < len(path) else len(path)} / {len(path) - 1}", True, (255, 255, 255))
            text_rect = text_surface.get_rect()
            text_rect.center = (
                (WINDOW_WIDTH-WINDOW_HEIGHT)/2, WINDOW_HEIGHT - spacing*3/4)
            window.blit(text_surface, text_rect)

            # Draw the walls
            for wall in state.state.walls:
                x, y = wall
                x = x * GRID_SIZE + car_spacing + WINDOW_WIDTH - WINDOW_HEIGHT + spacing
                y = y * GRID_SIZE + car_spacing + spacing

                width = GRID_SIZE - car_spacing
                height = GRID_SIZE - car_spacing

                resized_image = pygame.transform.scale(
                    wall_asset, (width, height))
                window.blit(resized_image, (x, y))

            # Draw the vehicles
            for vehicle in state.state.vehicles:
                image = red_car_asset if vehicle["id"] == "X" else (
                    other_car_asset_2x1 if vehicle["length"] == 2 else other_car_asset_3x1)
                x = vehicle["x"] * GRID_SIZE + car_spacing + \
                    WINDOW_WIDTH - WINDOW_HEIGHT + spacing
                y = vehicle["y"] * GRID_SIZE + car_spacing + spacing
                width = vehicle["length"] * GRID_SIZE - car_spacing * \
                    2 if vehicle["orientation"] == "H" else GRID_SIZE - \
                    car_spacing * 2
                height = vehicle["length"] * GRID_SIZE - car_spacing * \
                    2 if vehicle["orientation"] == "V" else GRID_SIZE - \
                    car_spacing * 2
                resized_image = pygame.transform.scale(
                    image if vehicle["orientation"] == "H" else pygame.transform.rotate(image, 270), (width, height))
                window.blit(resized_image, (x, y))

            # Update the display
            pygame.display.update()

            # Control the frame rate
            clock.tick(3 if not pause else 60)


def main():
    initial_state = RushHourPuzzle('puzzles/1.csv')
    RushHourPuzzle.printRushHourBoard(initial_state.board)
    goal_node, step = Search.aStar(initial_state, 1)
    if (goal_node is not None):
        print(f"Path cost: {goal_node.g}")
        print(f"Number of steps: {step}")
        print("Moves: {}".format(" ".join(map(str, goal_node.getSolution()))))
        root = Node(initial_state)
        game = Game("A Star (3)", goal_node, step)
        game.createSimulation(root)
    else:
        print("No Solution Found")


if __name__ == "__main__":
    main()
