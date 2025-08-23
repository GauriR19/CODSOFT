# -*- coding: utf-8 -*-


#TicTacToe

# -*- coding: utf-8 -*-
import math

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # 3x3 board stored in a 1D list
        self.human = 'O'  # Human player is 'O'
        self.ai = 'X'  # AI is 'X'

    def print_board(self):
        """Displays the Tic-Tac-Toe board."""
        for row in [self.board[i * 3:(i + 1) * 3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    def is_winner(self, player):
        """Checks if the given player has won."""
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]  # Diagonals
        ]
        return any(all(self.board[pos] == player for pos in pattern) for pattern in win_patterns)

    def available_moves(self):
        """Returns a list of available moves (empty spots)."""
        return [i for i in range(9) if self.board[i] == ' ']

    def is_full(self):
        """Checks if the board is full (draw condition)."""
        return ' ' not in self.board

    def minimax(self, is_maximizing):
        """Minimax algorithm for AI move selection."""
        if self.is_winner(self.ai):
            return 1  # AI wins
        if self.is_winner(self.human):
            return -1  # Human wins
        if self.is_full():
            return 0  # Draw

        if is_maximizing:
            best_score = -math.inf
            for move in self.available_moves():
                self.board[move] = self.ai
                score = self.minimax(False)
                self.board[move] = ' '  # Undo move
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = math.inf
            for move in self.available_moves():
                self.board[move] = self.human
                score = self.minimax(True)
                self.board[move] = ' '  # Undo move
                best_score = min(best_score, score)
            return best_score

    def best_move(self):
        """Finds the best move for AI using Minimax."""
        best_score = -math.inf
        move = None
        for i in self.available_moves():
            self.board[i] = self.ai
            score = self.minimax(False)
            self.board[i] = ' '  # Undo move
            if score > best_score:
                best_score = score
                move = i
        return move

    def play(self):
        """Main game loop allowing human vs AI gameplay."""
        print("Welcome to Tic-Tac-Toe! You are 'O', AI is 'X'.")
        self.print_board()

        while True:
            # Human move
            if not self.is_full():
                try:
                    human_move = int(input("Enter your move (1-9): ")) - 1
                    if human_move not in self.available_moves():
                        print("Invalid move. Try again.")
                        continue
                    self.board[human_move] = self.human
                    self.print_board()

                    if self.is_winner(self.human):
                        print("Congratulations! You win! ")
                        break
                except ValueError:
                    print("Please enter a valid number (1-9).")
                    continue
            else:
                print("It's a draw! ")
                break

            # AI move
            if not self.is_full():
                print("AI is making a move...")
                ai_move = self.best_move()
                self.board[ai_move] = self.ai
                self.print_board()

                if self.is_winner(self.ai):
                    print("AI wins! Better luck next time. ")
                    break
            else:
                print("It's a draw! ")
                break

# Start the game
if __name__ == "__main__":
    game = TicTacToe()
    game.play()
