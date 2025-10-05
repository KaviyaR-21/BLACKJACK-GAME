import random

class Cards:
  
  def __init__(self):
    self.cards ={
       'Two':2,
       'Three':3,
       'Four':4,
       'Five':5,
       'Six':6,
       'Seven':7,
       'Eight':8,
       'Nine':9,
       'Ten':10,
       'Jack':10,
       'Queen':10,
       'King':10,
       'Ace':11
       }
    self.suits =[
       'Spades',
       'Hearts',
       'Diamond',
       'Clubs'
       ]
    self.define_card_keys =list(self.cards.keys())
  
  def deck_of_cards(self):
   self.deck=[]
   for key in self.define_card_keys:
    for value in self.suits:
      self.deck.append(f"{key}:{value}")
   return self.deck
  
  def shuffle_all_cards(self):
   random.shuffle(self.deck)
   return(self.deck)
 
c = Cards()
before_shuffling_cards = c.deck_of_cards()
#print("BEFORE SHUFFLING CARDS\n", before_shuffling_cards,"\n")

  
after_shuffled_cards = c.shuffle_all_cards()
#print("AFTER CARDS ARE SHUFFLED!!!\n", after_shuffled_cards,"\n")



