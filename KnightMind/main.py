import tkinter as tk
from tkinter import messagebox
import chess
from engine import ChessAI

PIECES={"P":"♙","N":"♘","B":"♗","R":"♖","Q":"♕","K":"♔","p":"♟","n":"♞","b":"♝","r":"♜","q":"♛","k":"♚"}
class ChessApp:
    def __init__(self):
        self.root=tk.Tk();self.root.title("KnightMind");self.board=chess.Board();self.ai=ChessAI(3);self.selected=None;self.buttons={};self.status=tk.StringVar()
        grid=tk.Frame(self.root);grid.pack(padx=10,pady=10)
        for rank in range(7,-1,-1):
            for file in range(8):
                sq=chess.square(file,rank);b=tk.Button(grid,font=("Arial",28),width=2,height=1,command=lambda s=sq:self.click(s));b.grid(row=7-rank,column=file);self.buttons[sq]=b
        tk.Label(self.root,textvariable=self.status).pack();tk.Button(self.root,text="New game",command=self.reset).pack(pady=5);self.draw()
    def draw(self):
        for sq,b in self.buttons.items():
            piece=self.board.piece_at(sq);base="#f0d9b5" if (chess.square_file(sq)+chess.square_rank(sq))%2 else "#b58863";b.configure(text=PIECES.get(piece.symbol(),"") if piece else "",bg="#f6f669" if sq==self.selected else base)
        self.status.set(self.board.outcome().termination.name.replace("_"," ") if self.board.is_game_over() else ("White" if self.board.turn else "Black")+" to move")
    def click(self,sq):
        if self.board.is_game_over() or not self.board.turn:return
        if self.selected is None:
            p=self.board.piece_at(sq)
            if p and p.color==chess.WHITE:self.selected=sq
        else:
            move=chess.Move(self.selected,sq,promotion=chess.QUEEN if chess.square_rank(sq)==7 and self.board.piece_type_at(self.selected)==chess.PAWN else None);self.selected=None
            if move in self.board.legal_moves:self.board.push(move);self.draw();self.root.after(100,self.ai_move)
        self.draw()
    def ai_move(self):
        if not self.board.is_game_over():
            move=self.ai.choose_move(self.board)
            if move:self.board.push(move)
        self.draw()
        if self.board.is_game_over():messagebox.showinfo("Game over",self.status.get())
    def reset(self):self.board.reset();self.selected=None;self.draw()
    def run(self):self.root.mainloop()
if __name__=="__main__":ChessApp().run()
