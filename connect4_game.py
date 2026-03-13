# Student: Ruyi Cheng
# UPI: rche635
# Brief: Implements Connect 4 with Column/GameBoard classes, win checks,
# and a console game loop for two players.

class Column:
    def __init__(self, size=4):
        self.size = 4 if size < 4 else size
        self.cells = self.size * ['.']

    def add_piece(self, piece):
        for index, cell in enumerate(self.cells):
            if cell == '.':
                self.cells[index] = piece
                return
        raise ValueError("Column is full")

    def free_cells(self):
        return self.cells.count('.')

    def __str__(self):
        return ' '.join(reversed(self.cells))


class GameBoard:
    MIN_SIZE = 4
    WIN_LENGTH = 4

    def __init__(self, size):
        self.size = self.MIN_SIZE if size < self.MIN_SIZE else size
        self.columns = [Column(self.size) for i in range(self.size)]

    def add(self, col, piece):
        self.columns[col].add_piece(piece)

    def free_in_column(self, col):
        return self.columns[col].free_cells()

    def is_full(self):
        return all(column.free_cells() == 0 for column in self.columns)

    def __str__(self):
        lines = []
        for row_index in range(self.size - 1, -1, -1):
            row_list = [column.cells[row_index] for column in self.columns]
            lines.append(' '.join(row_list))

        separator = '-' * (2 * self.size - 1)
        numbers_bar = ' '.join(str(num) for num in range(self.size))
        return '\n'.join(lines) + '\n' + separator + '\n' + numbers_bar

    def has_consecutive(self, cells, piece):
        consecutive_count = 0
        for cell in cells:
            if cell == piece:
                consecutive_count += 1
                if consecutive_count == self.WIN_LENGTH:
                    return True
            else:
                consecutive_count = 0
        return False

    def check_winner_vertically(self, piece):
        # Check each column for a winning streak.
        for column in self.columns:
            if self.has_consecutive(column.cells, piece):
                return True
        return False

    def check_winner_horizontally(self, piece):
        # Build each row from columns and scan for a win.
        for row_index in range(self.size):
            row_cells = [column.cells[row_index] for column in self.columns]
            if self.has_consecutive(row_cells, piece):
                return True
        return False

    def get_diagonal(self, col_start, row_start, col_step, row_step):
        # Collect cells along a diagonal starting from a position.
        col_index = col_start
        row_index = row_start
        cells = []

        while 0 <= col_index < self.size and 0 <= row_index < self.size:
            cells.append(self.columns[col_index].cells[row_index])
            col_index += col_step
            row_index += row_step

        return cells

    def check_diagonals_from_columns(self, piece):
        # Diagonals that start on the top or bottom edge.
        for col_index in range(self.size):
            diagonal1 = self.get_diagonal(col_index, 0, 1, 1)
            if (
                len(diagonal1) >= self.WIN_LENGTH
                and self.has_consecutive(diagonal1, piece)
            ):
                return True
            diagonal2 = self.get_diagonal(col_index, self.size - 1, 1, -1)
            if (
                len(diagonal2) >= self.WIN_LENGTH
                and self.has_consecutive(diagonal2, piece)
            ):
                return True
        return False

    def check_diagonals_from_rows(self, piece):
        # Diagonals that start on the left edge (excluding corners).
        for row_index in range(1, self.size):
            diagonal3 = self.get_diagonal(0, row_index, 1, 1)
            if (
                len(diagonal3) >= self.WIN_LENGTH
                and self.has_consecutive(diagonal3, piece)
            ):
                return True
            diagonal4 = self.get_diagonal(0, row_index, 1, -1)
            if (len(diagonal4) >= self.WIN_LENGTH
                and self.has_consecutive(diagonal4, piece)
            ):
                return True
        return False

    def check_winner_diagonally(self, piece):
        return (
            self.check_diagonals_from_columns(piece) or
            self.check_diagonals_from_rows(piece)
        )

    def check_winner(self, piece):
        return (
            self.check_winner_vertically(piece) or
            self.check_winner_horizontally(piece) or
            self.check_winner_diagonally(piece)
        )


class Connect4Game:
    PLAYER_ONE = "x"
    PLAYER_TWO = "o"

    def __init__(self, size=4):
        self.board = GameBoard(size)
        self.current_piece = self.PLAYER_ONE
        self.winner = None

    def switch_piece(self):
        self.current_piece = (
            self.PLAYER_TWO if self.current_piece == self.PLAYER_ONE
            else self.PLAYER_ONE
        )

    def play_turn(self, col_index):
        self.board.add(col_index, self.current_piece)
        if self.board.check_winner(self.current_piece):
            self.winner = self.current_piece
            return
        self.switch_piece()

    def is_game_over(self):
        return self.winner is not None or self.board.is_full()

    def __str__(self):
        return str(self.board)


def get_board_size():
    # Fall back to 4 if the input is not a valid size.
    size_text = input("Enter the board size: ")
    if size_text.isdigit() and int(size_text) >= 4:
        board_size = int(size_text)
    else:
        board_size = 4
    return board_size


def read_column(game):
    max_size = game.board.size - 1
    prompt = f"Player {game.current_piece}, choose a column (0-{max_size}): "
    valid = False
    while not valid:
        user_input = input(prompt)
        try:
            col_index = int(user_input)
            if 0 <= col_index <= max_size:
                valid = True
            else:
                print(f"Invalid column. Choose between 0 and {max_size}.")
        except ValueError as message:
            print(message)
    return col_index


def print_result(game):
    if game.winner is None:
        print("Game Over! It's a draw.")
    else:
        print(f"Game Over! Player {game.current_piece} wins!")


def play_game(game):
    print(game.board)
    while not game.is_game_over():
        col_index = read_column(game)
        try:
            game.play_turn(col_index)
        except ValueError:
            print("Column is full")
        else:
            print(game.board)


def main():
    print("Welcome to Connect 4!")
    board_size = get_board_size()
    game = Connect4Game(board_size)
    play_game(game)
    print_result(game)
