from cardsdeck import after_shuffled_cards, Cards

class Drawcards:
 def __init__(self):
    self.dealer_card=[]
    self.player_card=[]
    
 def choose_cards_from_deck(self):
    chosen_cards = []
    for i in range(len(after_shuffled_cards)):
     chosen_cards.append(after_shuffled_cards.pop())
    return chosen_cards 

 def deal_cards(self, chosen_cards):
      self.dealer_card = [chosen_cards[0], chosen_cards[2]]
      self.player_card = [chosen_cards[1], chosen_cards[3]]
      #print("CARDS IN DEALER'S HAND:",[self.dealer_card[0]])
      #print("CARDS IN DEALER'S HAND:",self.dealer_card)
      #print("CARDS IN PLAYER'S HAND:",self.player_card,"\n")
  
d = Drawcards()
chosen_cards = d.choose_cards_from_deck()
d.deal_cards(chosen_cards)


  
