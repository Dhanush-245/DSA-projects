import unittest,chess
from engine import ChessAI
class ChessTests(unittest.TestCase):
    def test_ai_returns_legal_move(self):
        b=chess.Board();ai=ChessAI(1);move=ai.choose_move(b);self.assertIn(move,b.legal_moves)
    def test_material(self):
        b=chess.Board();ai=ChessAI();base=ai.evaluate(b);b.remove_piece_at(chess.D8);self.assertGreater(ai.evaluate(b),base)
if __name__=="__main__":unittest.main()
