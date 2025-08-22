class Player:
    def __init__(self, name: str, nationality: str, age: int) -> None:
        self._name = name
        self._nationality = nationality
        self._age = age
        self._boards = []
        
    @property
    def name(self):
        return self._name
    @property
    def nationality(self):
        return self._nationality
    @property
    def age(self):
        return self._age
    
    def add_boards(self,board):
        self._boards.append(board)
    @property
    def boards(self):
        return self._boards
    
    def __repr__(self) -> str:
        return f"{self._name},{self._nationality},{self._age}"

class Tournament:
    def __init__(self,name):
        self._name = name
        self._matches = []
    
    @property
    def name(self):
        return self._name
    
    def add_match(self,player,score):
        self._matches.append((player,score))    
    @property
    def match(self):
        return self._matches
