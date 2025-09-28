import pygame
import sys
from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder
from pathfinding.core.diagonal_movement import DiagonalMovement

class Pathfinder:
    def __init__(self, matrix, initial_position_roomba1, initial_position_roomba2):
        # setup
        self.matrix = matrix
        self.grid = Grid(matrix=matrix)
        self.select_surf = pygame.image.load('selection.png').convert_alpha()

        # pathfinding
        self.path = []

        # Roombas
        self.roomba1 = pygame.sprite.GroupSingle(Roomba(initial_position_roomba1, self.empty_path))
        self.roomba2 = pygame.sprite.GroupSingle(Roomba2(initial_position_roomba2, self.empty_path))

        # Flag for Roomba selection
        self.roomba_selected = False
        self.selected_roomba = None

    def empty_path(self):
        self.path = []

    def draw_active_cell(self):
        mouse_pos = pygame.mouse.get_pos()
        row =  mouse_pos[1] // 32
        col =  mouse_pos[0] // 32
        current_cell_value = self.matrix[row][col]
        if current_cell_value == 1:
            rect = pygame.Rect((col * 32, row * 32), (32, 32))
            screen.blit(self.select_surf, rect)

    def create_path(self):
        if self.roomba_selected:
            if self.selected_roomba == 1:
                roomba_sprite = self.roomba1.sprite
            elif self.selected_roomba == 2:
                roomba_sprite = self.roomba2.sprite
            else:
                return

            # start
            start_x, start_y = roomba_sprite.get_coord()
            start = self.grid.node(start_x, start_y)

            # end
            mouse_pos = pygame.mouse.get_pos()
            end_x, end_y = mouse_pos[0] // 32, mouse_pos[1] // 32
            end = self.grid.node(end_x, end_y)

            # path
            finder = AStarFinder(diagonal_movement=DiagonalMovement.always)
            path, _ = finder.find_path(start, end, self.grid)
            self.grid.cleanup()

            if self.selected_roomba == 1:
                self.roomba1.sprite.set_path(path)
            elif self.selected_roomba == 2:
                self.roomba2.sprite.set_path(path)

    def draw_path(self, roomba):
        if roomba == 1:
            roomba_sprite = self.roomba1.sprite
        elif roomba == 2:
            roomba_sprite = self.roomba2.sprite
        else:
            return

        if roomba_sprite.path:
            points = []
            for node in roomba_sprite.path:
                x = (node.x * 32) + 16
                y = (node.y * 32) + 16
                points.append((x, y))

            pygame.draw.lines(screen, '#4a4a4a', False, points, 5)

    def update(self):
        self.draw_active_cell()

        # Roomba 1 updating and drawing
        self.roomba1.update()
        self.draw_path(1)
        self.roomba1.draw(screen)

        # Roomba 2 updating and drawing
        self.roomba2.update()
        self.draw_path(2)
        self.roomba2.draw(screen)

    def select_roomba(self, roomba):
        self.roomba_selected = True
        self.selected_roomba = roomba

class Roomba(pygame.sprite.Sprite):
    def __init__(self, initial_position, empty_path):
        # basic
        super().__init__()
        self.image = pygame.image.load('roomba.png').convert_alpha()
        self.rect = self.image.get_rect(center=initial_position)

        # movement
        self.pos = self.rect.center
        self.speed = 3
        self.direction = pygame.math.Vector2(0, 0)

        # path
        self.path = []
        self.collision_rects = []
        self.empty_path = empty_path

    def get_coord(self):
        col = self.rect.centerx // 32
        row = self.rect.centery // 32
        return (col, row)

    def set_path(self, path):
        self.path = path
        self.create_collision_rects()
        self.get_direction()

    def create_collision_rects(self):
        if self.path:
            self.collision_rects = []
            for node in self.path:
                x = (node.x * 32) + 16
                y = (node.y * 32) + 16
                rect = pygame.Rect((x - 2, y - 2), (4, 4))
                self.collision_rects.append(rect)

    def get_direction(self):
        if self.collision_rects:
            start = pygame.math.Vector2(self.pos)
            end = pygame.math.Vector2(self.collision_rects[0].center)
            self.direction = (end - start).normalize()
        else:
            self.direction = pygame.math.Vector2(0, 0)
            self.path = []

    def check_collisions(self):
        if self.collision_rects:
            for rect in self.collision_rects:
                if rect.collidepoint(self.pos):
                    del self.collision_rects[0]
                    self.get_direction()
        else:
            self.empty_path()

    def update(self):
        self.pos += self.direction * self.speed
        self.check_collisions()
        self.rect.center = self.pos

class Roomba2(Roomba):
    def __init__(self, initial_position, empty_path):
        super().__init__(initial_position, empty_path)
        self.image = pygame.image.load('roomba2.png').convert_alpha()

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 736))
clock = pygame.time.Clock()

# game setup
bg_surf = pygame.image.load('map.png').convert()
matrix = [
	[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
	[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,1,0,0,1,1,1,1,1,0,0,0,0,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,1,0,0,1,1,1,1,1,0,0,0,0,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,0,0,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,0,0,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
	[0,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
	[0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,1,1,0,0,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
	[0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,1,1,0,0,1,0,0,1,1,1,1,0,0,0,0,0,0,1,1,1,0],
	[0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,0,0,0,0,0,0,1,1,1,0],
	[0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0],
	[0,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0],
	[0,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,0,0,0,0,1,1,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,1,1,1,0,0,0],
	[0,1,1,1,1,1,0,0,1,0,0,0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,0,0,1,1,1,1,0,0,0],
	[0,0,0,1,1,1,0,0,1,1,1,0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0],
	[0,0,0,1,1,1,1,1,1,1,1,0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0],
	[0,1,1,1,1,1,1,1,1,0,0,0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,0,0,1,1,0],
	[0,1,1,1,1,1,1,1,1,0,0,0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,0,0,1,1,0],
	[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
# Pathfinder initialization
initial_position_roomba1 = (60, 60)  # Define Roomba 1's initial position
initial_position_roomba2 = (60, 100) # Define Roomba 2's initial position
pathfinder = Pathfinder(matrix, initial_position_roomba1, initial_position_roomba2)

# UI setup
screen = pygame.display.set_mode((300, 100))
pygame.display.set_caption("Select Roomba")
font = pygame.font.Font(None, 36)
roomba_selected = False

while not roomba_selected:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                pathfinder.select_roomba(1)
                roomba_selected = True
            elif event.key == pygame.K_2:
                pathfinder.select_roomba(2)
                roomba_selected = True

    screen.fill((255, 255, 255))
    text1 = font.render("Press 1 for Roomba 1", True, (0, 0, 0))
    text2 = font.render("Press 2 for Roomba 2", True, (0, 0, 0))
    screen.blit(text1, (50, 20))
    screen.blit(text2, (50, 60))
    pygame.display.flip()

# Switch to game screen
screen = pygame.display.set_mode((1280, 736))

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pathfinder.create_path()

    screen.blit(bg_surf, (0, 0))
    pathfinder.update()

    pygame.display.update()
    clock.tick(60)
