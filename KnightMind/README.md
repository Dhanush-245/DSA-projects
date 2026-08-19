# KnightMind — Chess Engine

A playable chess application backed by `python-chess`, featuring legal move validation and an alpha-beta minimax opponent.

## Engine capabilities

- Check, checkmate, castling, en passant, and promotion rules
- Material and mobility evaluation
- Alpha-beta pruning and capture-first move ordering
- Interactive board with the player controlling White

```bash
python -m pip install -r requirements.txt
python main.py
python -m unittest -v test_engine.py
```

## Design

```text
Board state → Legal moves → Ordered game tree → Minimax → Alpha-beta cutoff → Best move
```

The default search depth balances responsiveness and playing strength. Increase `ChessAI(3)` cautiously: the game tree grows exponentially. Pawns currently auto-promote to queens.

This project is an educational engine and does not implement opening books, endgame tablebases, or time controls.

## Author

**Lingareddy Dhanush**
