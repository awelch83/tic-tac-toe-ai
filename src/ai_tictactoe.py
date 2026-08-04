class Board:

    def __init__(self):
        self.state = [0,0,0,0,0,0,0,0,0]

    def printboard(self):
        print(self.state[0:3])
        print(self.state[3:6])
        print(self.state[6:9])
        pass

board = Board()
board.printboard()
