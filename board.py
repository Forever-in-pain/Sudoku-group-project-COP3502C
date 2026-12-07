import pygame
from sudoku_generator import SudokuGenerator
from cell import Cell


class Board:

    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None

        if difficulty == "easy":
            removed_cells = 30
        elif difficulty == "medium":
            removed_cells = 40
        elif difficulty == "hard":
            removed_cells = 50

        generator = SudokuGenerator(9, removed_cells)
        generator.fill_values()

        self.solution = []
        for row in generator.board:
            self.solution.append(list(row))

        generator.remove_cells()
        self.board = generator.get_board()

        self.original_board = []
        for row in self.board:
            self.original_board.append(list(row))

        self.cells = []
        for r in range(9):
            row = []
            for c in range(9):
                row.append(Cell(self.board[r][c], r, c, self.screen))
            self.cells.append(row)

    def draw(self):
        cell_size = self.width // 9

        for i in range(10):
            if i % 3 == 0:
                line_width = 3
            else:
                line_width = 1
            pygame.draw.line(
                self.screen,
                (10, 10, 10),
                (0, i * cell_size),
                (self.width, i * cell_size),
                line_width,
            )
            pygame.draw.line(
                self.screen,
                (10, 10, 10),
                (i * cell_size, 0),
                (i * cell_size, self.height),
                line_width,
            )

        for r in range(9):
            for c in range(9):
                self.cells[r][c].draw()


    def select(self, row, col):
        if self.selected:
            r, c = self.selected
            self.cells[r][c].selected = False
        self.selected = (row, col)
        self.cells[row][col].selected = True

    def click(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            cell_size = self.width // 9
            return (y // cell_size, x // cell_size)
        return None

    def clear(self):
        if self.selected:
            r, c = self.selected
            if self.original_board[r][c] == 0:
                self.cells[r][c].set_cell_value(0)
                self.cells[r][c].set_sketched_value(0)
                self.update_board()

    def sketch(self, value):
        if self.selected:
            r, c = self.selected
            if self.original_board[r][c] == 0:
                self.cells[r][c].set_sketched_value(value)

    def place_number(self, value):
        if self.selected:
            r, c = self.selected
            if self.original_board[r][c] == 0:
                self.cells[r][c].set_cell_value(value)
                self.cells[r][c].set_sketched_value(0)
                self.update_board()

    def reset_to_original(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].set_cell_value(self.original_board[r][c])
                self.cells[r][c].set_sketched_value(0)
        self.update_board()

    def is_full(self):
        return self.find_empty() is None

    def update_board(self):
        for r in range(9):
            for c in range(9):
                self.board[r][c] = self.cells[r][c].value

    def find_empty(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].value == 0:
                    return (r, c)
        return None

    def check_board(self):
        self.update_board()
        return self.board == self.solution

