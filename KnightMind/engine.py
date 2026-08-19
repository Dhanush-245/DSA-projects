from __future__ import annotations
import random
import chess

VALUES={chess.PAWN:100,chess.KNIGHT:320,chess.BISHOP:330,chess.ROOK:500,chess.QUEEN:900,chess.KING:20000}
class ChessAI:
    def __init__(self,depth=3):self.depth=depth;self.nodes=0
    def evaluate(self,board):
        if board.is_checkmate():return -100000 if board.turn==chess.WHITE else 100000
        if board.is_game_over():return 0
        score=0
        for piece,value in VALUES.items():score+=len(board.pieces(piece,chess.WHITE))*value-len(board.pieces(piece,chess.BLACK))*value
        mobility=board.legal_moves.count();score+=(mobility if board.turn==chess.WHITE else -mobility)*2
        return score
    def choose_move(self,board):
        self.nodes=0;moves=list(board.legal_moves);random.shuffle(moves);moves.sort(key=lambda m:board.is_capture(m),reverse=True)
        maximizing=board.turn==chess.WHITE;best_score=-float("inf") if maximizing else float("inf");best=None
        for move in moves:
            board.push(move);score=self._search(board,self.depth-1,-float("inf"),float("inf"));board.pop()
            if (maximizing and score>best_score) or (not maximizing and score<best_score):best_score,best=score,move
        return best
    def _search(self,board,depth,alpha,beta):
        self.nodes+=1
        if depth==0 or board.is_game_over():return self.evaluate(board)
        if board.turn==chess.WHITE:
            value=-float("inf")
            for move in board.legal_moves:
                board.push(move);value=max(value,self._search(board,depth-1,alpha,beta));board.pop();alpha=max(alpha,value)
                if alpha>=beta:break
            return value
        value=float("inf")
        for move in board.legal_moves:
            board.push(move);value=min(value,self._search(board,depth-1,alpha,beta));board.pop();beta=min(beta,value)
            if alpha>=beta:break
        return value
