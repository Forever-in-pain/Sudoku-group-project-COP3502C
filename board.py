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
            empty = 30
        elif difficulty == "medium":
            empty = 40
        elif difficulty == "hard":
            empty = 50

        generator = SudokuGenerator(9, empty)
        generator.fill_values()
        self.solution = [row[:] for row in generator.board]
        generator.remove_cells()

        self.board = generator.get_board()
        self.original_board = [row[:] for row in self.board]

        self.cells = [
            [Cell(self.board[r][c], r, c, self.screen) for c in range(9)]
            for r in range(9)
        ]

    def clear(self):
        if self.selected:
            row, col = self.selected
            if self.original_board[row][col] == 0:
                self.cells[row][col].set_cell_value(0)
                self.cells[row][col].set_sketched_value(0)
                self.update_board()

    def place_number(self, value):
        if self.selected:
            row, col = self.selected
            if self.original_board[row][col] == 0:
                self.cells[row][col].set_cell_value(value)
                self.cells[row][col].set_sketched_value(0)
                self.update_board()

    def reset_to_original(self):
        for r in range(9):
            for c in range(9):
                orig_val = self.original_board[r][c]
                self.cells[r][c].set_cell_value(orig_val)
                self.cells[r][c].set_sketched_value(0)
        self.update_board()

    def is_full(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].value == 0:
                    return False
        return True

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

