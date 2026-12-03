"""Puzzle type registry, display names and plain-language level definitions."""
from . import sudoku, logicgrid, maze, wordsearch, cryptogram, kakuro, cagemath, futoshiki, nonogram

TYPES = {
    "sudoku": sudoku, "logicgrid": logicgrid, "maze": maze, "wordsearch": wordsearch,
    "cryptogram": cryptogram, "kakuro": kakuro, "cagemath": cagemath, "futoshiki": futoshiki, "nonogram": nonogram,
}
NAMES = {
    "sudoku": "Sudoku", "logicgrid": "Logic Grid", "maze": "Maze", "wordsearch": "Word Search",
    "cryptogram": "Cryptogram", "kakuro": "Kakuro", "cagemath": "Cage Math", "futoshiki": "Futoshiki", "nonogram": "Nonogram",
}
LEVEL_ORDER = ["kids4", "kids6", "kids", "easy", "medium", "hard", "expert"]
LEVEL_LABEL = {"kids4": "Kids 4x4", "kids6": "Kids 6x6", "kids": "Kids", "easy": "Easy", "medium": "Medium", "hard": "Hard", "expert": "Expert"}

LEVEL_DESC = {
    "sudoku": {
        "kids4": "4x4 grid with the numbers 1 to 4. A first step into sudoku.",
        "kids6": "6x6 grid with the numbers 1 to 6, boxes 2 by 3. Many starting numbers.",
        "easy": "9x9. Many starting numbers. Every step is the only number that fits a box.",
        "medium": "9x9. Fewer starting numbers. You will need to find where a number can go in only one place in a row, column or box.",
        "hard": "9x9. Needs pairs and pointing-line logic. Still no guessing.",
        "expert": "9x9. Fewest starting numbers. The simple techniques run out, so expect trial and error or advanced logic.",
    },
    "logicgrid": {
        "kids": "3 groups of 3 things, a few easy clues.",
        "easy": "3 groups of 4 things.",
        "medium": "4 groups of 4 things.",
        "hard": "4 groups of 5 things.",
        "expert": "5 groups of 5 things, with order and neighbor clues.",
    },
    "maze": {
        "kids": "Small maze, big corridors.",
        "easy": "12 by 16 cells.", "medium": "18 by 24 cells.", "hard": "24 by 32 cells.", "expert": "30 by 40 cells, long winding route.",
    },
    "wordsearch": {
        "kids": "10x10, 7 words, left to right and top to bottom only.",
        "easy": "12x12, 9 words, left to right and top to bottom.",
        "medium": "15x15, 12 words, adds diagonals.",
        "hard": "18x18, 16 words, all 8 directions including backward.",
        "expert": "21x21, 22 words, all 8 directions, longer words.",
    },
    "cryptogram": {
        "kids": "Short proverbs with 4 hint letters.",
        "easy": "A famous line with 3 hint letters.",
        "medium": "A famous line with 1 hint letter.",
        "hard": "A longer line, no hints.",
        "expert": "A long line, no hints, and no word breaks (letters grouped in fives).",
    },
    "kakuro": {
        "kids": "6x6, many digits given.", "easy": "7x7, some digits given.", "medium": "7x7, fewer digits given.",
        "hard": "8x8, longer runs.", "expert": "9x9, longest runs, fewest digits given.",
    },
    "cagemath": {
        "kids": "4x4, adding only.", "easy": "4x4, add, subtract and multiply.", "medium": "5x5, all four operations.",
        "hard": "6x6, all four operations.", "expert": "6x6, big cages.",
    },
    "futoshiki": {
        "kids": "4x4, 4 digits given.", "easy": "5x5, 3 digits given.", "medium": "5x5, 1 digit given.",
        "hard": "6x6, 2 digits given, fewer signs.", "expert": "5x5, no digits given, fewest signs.",
    },
    "nonogram": {
        "kids": "5x5.", "easy": "10x10.", "medium": "15x15.", "hard": "20x20.", "expert": "25x25.",
    },
}

# puzzles per page (8.5x11). 6x9 books use PAGE_SHRINK.
PERPAGE = {
    "sudoku": {"kids4": 4, "kids6": 4, "easy": 2, "medium": 2, "hard": 2, "expert": 2},
    "logicgrid": {"kids": 2, "easy": 1, "medium": 1, "hard": 1, "expert": 1},
    "maze": {"kids": 2, "easy": 1, "medium": 1, "hard": 1, "expert": 1},
    "wordsearch": {"kids": 2, "easy": 1, "medium": 1, "hard": 1, "expert": 1},
    "cryptogram": {"kids": 4, "easy": 3, "medium": 3, "hard": 3, "expert": 3},
    "kakuro": {"kids": 2, "easy": 2, "medium": 2, "hard": 1, "expert": 1},
    "cagemath": {"kids": 4, "easy": 4, "medium": 2, "hard": 2, "expert": 2},
    "futoshiki": {"kids": 4, "easy": 2, "medium": 2, "hard": 2, "expert": 2},
    "nonogram": {"kids": 4, "easy": 2, "medium": 1, "hard": 1, "expert": 1},
}
KEY_PERPAGE = {"sudoku": 6, "logicgrid": 4, "maze": 4, "wordsearch": 4, "cryptogram": 8, "kakuro": 6,
               "cagemath": 12, "futoshiki": 12, "nonogram": 6}
KEY_PERPAGE_KIDS_SUDOKU = 12
SHRINK_6X9 = {12: 6, 6: 4, 4: 2}
