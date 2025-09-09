from math import inf
import pygame
import time
from copy import deepcopy
from utility import getParent

MAX = +1 
MIN = -1
DELAY = 500
GRAY = (192, 192, 192)
VERY_DARK_GRAY = (71, 71, 71)
DARK_GRAY = (105, 105, 105)
BLUE = (55, 69, 78) 
RED = (190, 29 ,33)


class Play:
    
    @staticmethod
    def minimax(node, depth, states, player=MAX):
        if (depth == 0):
            node.explored = True
            states.append(deepcopy(getParent(node)))
        else:
            if (player == MAX):
                node.value = -inf
                node.explored = True
                states.append(deepcopy(getParent(node)))

                child = node.leftChild
                Play.minimax(child, depth-1, states, -player)

                if (child.value > node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))

                child = node.rightChild
                Play.minimax(child, depth-1, states, -player)
                if (child.value > node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))
            
            else:
                node.value = +inf
                node.explored = True
                states.append(deepcopy(getParent(node)))

                child = node.leftChild
                Play.minimax(child, depth-1, states, -player)

                if (child.value < node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))

                child = node.rightChild
                Play.minimax(child, depth-1, states,-player)
                
                if (child.value < node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))

            if (node.parent == None):
                return states

    @staticmethod
    def minimaxAlphaBetaPruning(node, depth, states, alpha=-inf, beta=+inf, player=MAX):
        if (depth == 0):
            node.explored = True
            states.append(deepcopy(getParent(node)))
        else:
            if (player == MAX):
                node.value = -inf
                node.explored = True
                node.alpha = alpha
                node.beta = beta
                states.append(deepcopy(getParent(node)))

                child = node.leftChild
                Play.minimaxAlphaBetaPruning(child, depth-1, states, alpha, beta, -player)

                if (child.value > node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))

                if (node.value >= beta):
                    return
                
                if (node.value > alpha):
                    alpha = node.value

                node.alpha = alpha
                node.beta = beta
                states.append(deepcopy(getParent(node)))

                child = node.rightChild
                Play.minimaxAlphaBetaPruning(child, depth-1, states, alpha, beta, -player)
                if (child.value > node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))

                if (node.value >= beta):
                    return
                
                if (node.value > alpha):
                    alpha = node.value

                node.alpha = alpha
                node.beta = beta
                states.append(deepcopy(getParent(node)))
            
            else:
                node.value = +inf
                node.explored = True
                node.alpha = alpha
                node.beta = beta
                states.append(deepcopy(getParent(node)))

                child = node.leftChild
                Play.minimaxAlphaBetaPruning(child, depth-1, states, alpha, beta, -player)

                if (child.value < node.value):
                    node.value = child.value
                    node.path = child
                
                states.append(deepcopy(getParent(node)))
                    
                if (node.value <= alpha):
                    return
                
                if (node.value < beta):
                    beta = node.value

                node.alpha = alpha
                node.beta = beta
                states.append(deepcopy(getParent(node)))

                child = node.rightChild
                Play.minimaxAlphaBetaPruning(child, depth-1, states, alpha, beta, -player)
                
                if (child.value < node.value):
                    node.value = child.value
                    node.path = child

                states.append(deepcopy(getParent(node)))
                    
                if (node.value <= alpha):
                    return
                
                if (node.value < beta):
                    beta = node.value

                node.alpha = alpha
                node.beta = beta
                states.append(deepcopy(getParent(node)))


            if (node.parent == None):
                return states     

class Node:
    def __init__(self, parent=None, explored=False, depth=0, value=None):
        self.parent = parent
        self.value = value
        self.depth = depth
        self.path = None        
        self.leftChild = None
        self.rightChild = None
        self.explored = explored
        self.alpha = None
        self.beta = None
        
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
        y = 150 + i * 100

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

        if self.alpha and self.beta:
            text_surface = font_small.render(f"a={self.alpha}", True, VERY_DARK_GRAY)
            text_rect = text_surface.get_rect()
            text_rect.center = (center[0], center[1]-65)
            screen.blit(text_surface, text_rect)

            text_surface = font_small.render(f"b={self.beta}", True, VERY_DARK_GRAY)
            text_rect = text_surface.get_rect()
            text_rect.center = (center[0], center[1]-50)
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
            if node.parent is not None and node == node.parent.path:
                p = node.parent
                node.display(RED, player)
                while p.parent is not None and p == p.parent.path:
                    p.display(RED,player)
                    p = p.parent

            elif node.explored:
                node.display(BLUE, player)
            else:
                node.display(DARK_GRAY, player)
            self.drawTree(node.leftChild, depth - 1, MAX if player == MIN else MIN)
            self.drawTree(node.rightChild, depth - 1, MAX if player == MIN else MIN)
        
    def drawline(self, node):
        if node.leftChild is not None:
            child = node.leftChild 
            point1 = node.getCenter(node.getCords())
            point2 = child.getCenter(child.getCords())

            pygame.draw.line(screen, DARK_GRAY, point1, point2, 3)

            self.drawline(child)
            
        if node.rightChild is not None:
            child = node.rightChild 
            point1 = node.getCenter(node.getCords())
            point2 = child.getCenter(child.getCords())

            pygame.draw.line(screen, DARK_GRAY, point1, point2, 3)

            self.drawline(child)

        if node is not None:
            if node.parent is not None and node == node.parent.path:
                p = node.parent
                point1 = node.getCenter(node.getCords())
                point2 = p.getCenter(p.getCords())
                pygame.draw.line(screen, RED, point1, point2, 3)

                while p.parent is not None and p == p.parent.path:
                    point1 = p.getCenter(p.getCords())
                    point2 = p.parent.getCenter(p.parent.getCords())
                    pygame.draw.line(screen, RED, point1, point2, 3)
                    p = p.parent

            elif node.parent is not None and node.explored and node.parent.explored:
                point1 = node.getCenter(node.getCords())
                point2 = node.parent.getCenter(node.parent.getCords())
                pygame.draw.line(screen, BLUE, point1, point2, 3)
            elif node.parent is not None:
                point1 = node.getCenter(node.getCords())
                point2 = node.parent.getCenter(node.parent.getCords())
                pygame.draw.line(screen, DARK_GRAY, point1, point2, 3)

def main():
    pygame.init()

    global screen, w, h, font, font_small, font_big
    w = 1280 
    h = 720
    screen = pygame.display.set_mode(((w, h)))

    font = pygame.font.Font("./fonts/Roboto-Regular.ttf", 20)
    font_small = pygame.font.Font("./fonts/Roboto-Regular.ttf", 15)
    font_big = pygame.font.Font("./fonts/Roboto-Regular.ttf", 30)

    pygame.display.set_caption("Minmax Alphabeta Pruning")

    tree = Tree()
    values = [10, 5, 7, 11, 12, 8, 9, 8, 5, 12, 11, 12, 9, 8, 7, 10]
    depth = 4

    running = True   
    draw = True    
    
    states = []
    while running:
        # RGB coloring of the screen
        screen.fill(GRAY)
        
        # Add the quit event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


        for i in range(depth+1):
            text_surface = font.render("MAX" if (i % 2 == 0) else "MIN", True, VERY_DARK_GRAY)
            text_rect = text_surface.get_rect()
            text_rect.x = 25
            text_rect.y = 165 + i * 100
        
            screen.blit(text_surface, text_rect)

        text_surface = font_big.render("Minimax Alpha-Beta Pruning", True, VERY_DARK_GRAY)
        
        text_rect = text_surface.get_rect()
        text_rect.center = (w/2, 50)
        screen.blit(text_surface, text_rect)

        if draw == True:   
            tree.createEmptyTree(tree.root_node, depth, values)
            tree.printTree(tree.root_node)

            states.append(deepcopy(tree.root_node))
            #states = Play.minimax(tree.root_node, depth, states, player=MAX)
            states = Play.minimaxAlphaBetaPruning(tree.root_node, depth, states, player=MAX)

            draw = False  

        if len(states) > 0:
            state = states.pop(0)
            tree.drawline(state)
            tree.drawTree(state, depth, player=MAX)
            pygame.display.update()
            pygame.time.delay(DELAY)
        
    pygame.quit()
if __name__ == "__main__":
    main()
