import tkinter as tk
from tkinter import messagebox
import random

# --- Core Logic from UnbeatableTicTacToe.py ---

def makeMove(board, letter, move):
    board[move] = letter

def isWinner(bo, le):
    return ((bo[7] == le and bo[8] == le and bo[9] == le) or #across the top
        (bo[4] == le and bo[5] == le and bo[6] == le) or #across the middle
        (bo[1] == le and bo[2] == le and bo[3] == le) or #across the bottom
        (bo[7] == le and bo[4] == le and bo[1] == le) or #down the left
        (bo[8] == le and bo[5] == le and bo[2] == le) or #down the middle
        (bo[9] == le and bo[6] == le and bo[3] == le) or #down the right
        (bo[7] == le and bo[5] == le and bo[3] == le) or #diagonal
        (bo[9] == le and bo[5] == le and bo[1] == le)) # diagonal

def getBoardCopy(board):
    return list(board)

def isSpaceFree(board, move):
    return board[move] == ' '

def chooseRandomMoveFromList(board, movesList):
    possibleMoves = [i for i in movesList if isSpaceFree(board, i)]
    if len(possibleMoves) != 0:
        return random.choice(possibleMoves)
    else:
        return None

def moveAgainstPlayer(board, computerLetter):
    playerLetter = 'O' if computerLetter == 'X' else 'X'
    bo = board
    pL = playerLetter

    if isSpaceFree(board, 5):
        return 5

    # Check if computer could win on his next move
    for i in range(1, 10):
        copy = getBoardCopy(board)
        if isSpaceFree(copy, i):
            makeMove(copy, computerLetter, i)
            if isWinner(copy, computerLetter):
                return i

    # Check if the player could win on his next move and block it
    for i in range(1, 10):
        copy = getBoardCopy(board)
        if isSpaceFree(copy, i):
            makeMove(copy, playerLetter, i)
            if isWinner(copy, playerLetter):
                return i

    if (bo[1] == pL and bo[9] == pL) or (bo[7] == pL and bo[3] == pL):
        return chooseRandomMoveFromList(board, [2,4,6,8])

    # Try to take one of the corners, if it is a valid move.
    move = chooseRandomMoveFromList(board, [9,7,3,1])
    if move != None:
        return move

    # Try to take the center, if it is a valid move
    if isSpaceFree(board, 5):
        return 5

    # Take on of the sides if there's no other move
    return chooseRandomMoveFromList(board, [2,4,6,8])

def getComputerMove(board, computerLetter):
    playerLetter = 'O' if computerLetter == 'X' else 'X'

    # Check if he could win on his next move
    for i in range(1, 10):
        copy = getBoardCopy(board)
        if isSpaceFree(copy, i):
            makeMove(copy, computerLetter, i)
            if isWinner(copy, computerLetter):
                return i

    # Check if the player could win on his next move and block it
    for i in range(1, 10):
        copy = getBoardCopy(board)
        if isSpaceFree(copy, i):
            makeMove(copy, playerLetter, i)
            if isWinner(copy, playerLetter):
                return i

    # Try to take one of the corners, if it is a valid move.
    move = chooseRandomMoveFromList(board, [9,7,3,1])
    if move != None:
        return move

    # Try to take the center, if it is a valid move
    if isSpaceFree(board, 5):
        return 5

    # Take on of the sides if there's no other move
    return chooseRandomMoveFromList(board, [2,4,6,8])

def isBoardFull(board):
    for i in range(1, 10):
        if isSpaceFree(board, i):
            return False
    return True

# --- GUI Implementation ---

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Unbeatable Tic Tac Toe")
        self.root.configure(bg='#2C3E50') # Dark blue-grey background
        
        self.playerScore = 0
        self.computerScore = 0
        self.draws = 0
        
        self.playerLetter = 'X'
        self.computerLetter = 'O'
        
        # Define colors and fonts
        self.bg_color = '#2C3E50'
        self.fg_color = '#ECF0F1'
        self.btn_color = '#34495E'
        self.x_color = '#E74C3C' # Soft red
        self.o_color = '#3498DB' # Soft blue
        self.font_main = ('Segoe UI', 12)
        self.font_score = ('Segoe UI', 14, 'bold')
        self.font_btn = ('Segoe UI', 24, 'bold')
        
        self.setup_ui()
        self.reset_game()

    def setup_ui(self):
        # Header/Title
        title_label = tk.Label(self.root, text="TIC TAC TOE", font=('Segoe UI', 28, 'bold'), 
                             bg=self.bg_color, fg=self.fg_color, pady=10)
        title_label.pack()

        # Score frame
        score_frame = tk.Frame(self.root, bg=self.bg_color)
        score_frame.pack(pady=10)
        
        self.score_label = tk.Label(score_frame, text=self.get_score_text(), font=self.font_score,
                                   bg=self.bg_color, fg='#F1C40F') # Golden color for scores
        self.score_label.pack()
        
        # Board frame
        self.board_frame = tk.Frame(self.root, bg='#7F8C8D', padx=2, pady=2) # Border effect
        self.board_frame.pack(padx=20, pady=10)
        
        self.buttons = {}
        # NumPad layout mapping: (row, col)
        layout = {
            7: (0, 0), 8: (0, 1), 9: (0, 2),
            4: (1, 0), 5: (1, 1), 6: (1, 2),
            1: (2, 0), 2: (2, 1), 3: (2, 2)
        }
        
        for i in range(1, 10):
            r, c = layout[i]
            btn = tk.Button(self.board_frame, text=' ', font=self.font_btn, 
                           width=4, height=1, bg=self.btn_color, fg=self.fg_color,
                           activebackground='#5D6D7E', relief='flat',
                           command=lambda x=i: self.on_click(x))
            btn.grid(row=r, column=c, padx=1, pady=1, sticky='nsew')
            self.buttons[i] = btn

        # Footer Frame for controls
        footer_frame = tk.Frame(self.root, bg=self.bg_color)
        footer_frame.pack(pady=20)

        tk.Button(footer_frame, text="RESET SCORES", font=('Segoe UI', 10, 'bold'),
                  bg='#C0392B', fg='white', relief='flat', padx=10,
                  command=self.reset_scores).pack(side='left', padx=10)
        
        tk.Button(footer_frame, text="NEW GAME", font=('Segoe UI', 10, 'bold'),
                  bg='#27AE60', fg='white', relief='flat', padx=10,
                  command=self.reset_game).pack(side='left', padx=10)

    def get_score_text(self):
        return f"YOU: {self.playerScore}   |   AI: {self.computerScore}   |   DRAWS: {self.draws}"

    def reset_scores(self):
        self.playerScore = 0
        self.computerScore = 0
        self.draws = 0
        self.update_score_label()
        self.reset_game()

    def update_score_label(self):
        self.score_label.config(text=self.get_score_text())

    def reset_game(self):
        self.board = [' '] * 10
        for btn in self.buttons.values():
            btn.config(text=' ', state='normal', bg=self.btn_color)
        
        # Decide who goes first
        self.turn = 'computer' if random.randint(0, 1) == 0 else 'player'
        self.firstMove = self.turn
        self.moveInTheMiddleForTie = True
        
        if self.turn == 'computer':
            self.root.after(600, self.computer_move)

    def on_click(self, move):
        if self.turn == 'player' and isSpaceFree(self.board, move):
            self.make_move(move, self.playerLetter)
            if self.check_game_over(self.playerLetter):
                return
            
            self.turn = 'computer'
            self.root.after(600, self.computer_move)

    def make_move(self, move, letter):
        makeMove(self.board, letter, move)
        color = self.x_color if letter == 'X' else self.o_color
        self.buttons[move].config(text=letter, state='disabled', 
                                 disabledforeground=color)

    def computer_move(self):
        if self.firstMove == 'player':
            move = moveAgainstPlayer(self.board, self.computerLetter)
        else:
            move = getComputerMove(self.board, self.computerLetter)
            
        if move:
            self.make_move(move, self.computerLetter)
            if self.check_game_over(self.computerLetter):
                return
            self.turn = 'player'

    def check_game_over(self, last_letter):
        if isWinner(self.board, last_letter):
            if last_letter == self.playerLetter:
                messagebox.showinfo("Game Over", "Hooray, you have won the game!")
                self.playerScore += 1
            else:
                messagebox.showinfo("Game Over", "The computer has won.")
                self.computerScore += 1
            self.update_score_label()
            self.reset_game()
            return True
        
        if isBoardFull(self.board):
            messagebox.showinfo("Game Over", "The Game is a Tie")
            self.draws += 1
            self.update_score_label()
            self.reset_game()
            return True
        
        return False

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
