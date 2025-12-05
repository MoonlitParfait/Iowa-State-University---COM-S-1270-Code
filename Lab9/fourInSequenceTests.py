#Thomas Reece      11-20-2025
#Lab week 9 - this program uses units tests to determine if there are bugs in the functions of fourInSequence.py

import testingBoards
import fourInSequence

def test_checkForNextMoveWin():
    assert fourInSequence.checkForNextMoveWin(testingBoards.oNextWin,1) == -1
    assert fourInSequence.checkForNextMoveWin(testingBoards.oNextWin,2) == 3


def testing_checkAdjacent():
    assert fourInSequence.checkAdjacent(testingBoards.adjBoard,2) == -1

def testing_checkDraw():
    assert fourInSequence.checkDraw(testingBoards.drawBoard,) == True

def testing_checkWinner():
    assert fourInSequence.checkWinner(testingBoards.xWinBoard,1) == True