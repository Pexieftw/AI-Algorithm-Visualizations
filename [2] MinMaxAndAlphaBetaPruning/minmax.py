from math import inf
import pygame
import time

MAX = +1 
MIN = -1
DELAY = 500
GRAY = (105, 105, 105)
BLUE = (53, 66, 75)
RED = (152, 41, 44)
class Play:
    
    @staticmethod
    def minimax(node, depth, player=MAX):
        if (depth == 0):

            node.display(BLUE, player)
            pygame.display.update()
            pygame.time.delay(DELAY)
            checkEvents()

        else:
            if (player == MAX):
                node.value = -inf

                node.display(BLUE,player)
                pygame.display.update()
                pygame.time.delay(DELAY)
                checkEvents()

                child = node.leftChild
                Play.minimax(child, depth-1, -player)

                if (child.value >= node.value):
                    if node.path:
                        node.path.display(BLUE,player)
                    node.value = child.value
                    node.path = child
                    child.display(RED, player)
                    node.display(BLUE, player)

                pygame.display.update()
                pygame.time.delay(DELAY)
                checkEvents()

                child = node.rightChild
                Play.minimax(child, depth-1, -player)
                if (child.value >= node.value):
                    if node.path:
                        node.path.display(BLUE,player)
                    node.value = child.value
                    node.path = child
                    child.display(RED, player)
                    node.display(BLUE, player)
                
                node.display(RED, player)

                pygame.display.update()
                pygame.time.delay(DELAY)
                checkEvents()
            
            else:
                node.value = +inf

                node.display(BLUE,player)
                pygame.display.update()
                pygame.time.delay(DELAY)
                checkEvents() 

                child = node.leftChild
                Play.minimax(child, depth-1, -player)

                if (child.value <= node.value):
                    if node.path:
                        node.path.display(BLUE,player)
                    node.value = child.value
                    node.path = child
                    child.display(RED, player)
                    node.display(BLUE, player)

                pygame.display.update()
                pygame.time.delay(DELAY)
                checkEvents() 


                child = node.rightChild
                Play.minimax(child, depth-1, -player)
                
                if (child.value <= node.value):
                    if node.path:
                        node.path.display(BLUE,player)
                    node.value = child.value
                    node.path = child
                    child.display(RED, player)
                    node.display(BLUE, player)
                node.display(RED, player)

                pygame.display.update()
                pygame.time.delay(DELAY)
                checkEvents()

    @staticmethod
    def minimaxAlphaBetaPruning(screen, node, depth, alpha=-inf, beta=+inf, player=MAX):
        pass        

class Node:
    def __init__(self, parent=None, explored=False, depth=0, value=None):
        self.parent = parent
        self.value = value
        self.depth = depth
        self.path = None        
        self.leftChild = None
        self.rightChild = None
        self.explored = explored
        
    def getCords(self):
        i = self.depth
        j = 0

        prev = self
        curr = prev.parent

        factor = 1
        while curr is not None:
            if curr.rightChild == prev:
                j += factor 
            prev = curr
            curr = curr.parent
            factor *= 2

        
        x_initial_line_position = (w - 200) / (2 ** (i+1))
        x_shift = x_initial_line_position * 2
        x = x_initial_line_position - 25 + 100 + j*x_shift 
        y = 100 + i * 100

        if (i % 2 == 1):
            return [(x, y), (x + 50, y), (x + 25, y + 50)]
        else:
            return [(x + 25, y), (x, y + 50), (x + 50, y + 50)]

    
    def getCenter(self, position):
        center_x = (position[0][0] + position[1][0] + position[2][0]) / 3
        center_y = (position[0][1] + position[1][1] + position[2][1]) / 3

        return (center_x, center_y)

    def display(self, color, player):

        position = self.getCords()
        center = self.getCenter(position)
        pygame.draw.polygon(screen, color, position)

        if self.value:
            text_surface = font.render(f"{self.value}", True, (255, 255, 255))
            text_rect = text_surface.get_rect()
            text_rect.center = center
            screen.blit(text_surface, text_rect)

class Tree:
    def __init__(self):
        self.root_node = Node(parent=None)

    def createEmptyTree(self, node, depth, values):    
        if depth == 0:
            if values:
                node.value = values.pop(0)
            return node
        
        node.leftChild = self.createEmptyTree(Node(node, False, node.depth + 1), depth - 1, values)
        node.rightChild = self.createEmptyTree(Node(node, False, node.depth + 1), depth - 1, values)
        
        return node

    def printTree(self, node, level=0, prefix="Root: "):
        if node is not None:
            print(" " * (level * 4) + prefix + str(node.value))
            self.printTree(node.leftChild, level + 1, "L--- ")
            self.printTree(node.rightChild, level + 1, "R--- ")


    def drawTree(self, node, depth, player):
        if node is not None:
            if node.explored:
                node.display(BLUE, player)
            node.display(GRAY, player)
            self.drawTree(node.leftChild, depth - 1, MAX if player == MIN else MIN)
            self.drawTree(node.rightChild, depth - 1, MAX if player == MIN else MIN)
        
    def drawline(self, node):
        if node.leftChild is not None:
            child = node.leftChild 
            point1 = node.getCenter(node.getCords())
            point2 = child.getCenter(child.getCords())

            pygame.draw.line(screen, GRAY, point1, point2, 3)

            self.drawline(child)
            
        if node.rightChild is not None:
            child = node.rightChild 
            point1 = node.getCenter(node.getCords())
            point2 = child.getCenter(child.getCords())

            pygame.draw.line(screen, GRAY, point1, point2, 3)

            self.drawline(child)




def checkEvents():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()



def main():
    pygame.init()

    global screen, w, h, font, running
    w = 1280 
    h = 720
    screen = pygame.display.set_mode(((w, h)))

    font = pygame.font.Font("./fonts/Roboto-Regular.ttf", 20)

    pygame.display.set_caption("Minmax")

    tree = Tree()
    values = [10, 5, 7, 11, 12, 8, 9, 8, 5, 12, 11, 12, 9, 8, 7, 10]
    depth = 4

    running = True   
    draw = True    
    
    while running:
        screen.fill((192, 192, 192))
        
        checkEvents()


        for i in range(depth+1):
            text_surface = font.render("MAX" if (i % 2 == 0) else "MIN", True, (0, 0, 0))
            text_rect = text_surface.get_rect()
            text_rect.x = 25
            text_rect.y = 115 + i * 100
        
            screen.blit(text_surface, text_rect)


        if draw == True:   
            tree.createEmptyTree(tree.root_node, depth, values)
            tree.printTree(tree.root_node)
            tree.drawline(tree.root_node)
            tree.drawTree(tree.root_node, depth, player=MAX)
            Play.minimax(tree.root_node, depth, player=MAX)
            draw = False         
        
    pygame.quit()
if __name__ == "__main__":
    main()
