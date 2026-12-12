

import collections
from random import choice


Card = collections.namedtuple('Card', ['rank', 'suit'])


class FrenchDeck:
    ranks = list(map(str, range(2, 11))) + list('JQKA')
    suits = "spades diamonds clubs hearts".split()
    
    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]
        # print(self._cards)
        
    def __len__(self):
        print("Executing __len__()...")
        return len(self._cards)
    
    def __getitem__(self, idx):
        return self._cards[idx]
        
    
    
        
if __name__ == '__main__':
    f = FrenchDeck()
    print(f"Length: {len(f)}")
    print(f[1])
    print(choice(f))
    
    for card in f: # doctest: +ELLIPSIS
        print(card)