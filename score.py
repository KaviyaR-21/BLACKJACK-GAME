from cardsdeck import after_shuffled_cards, Cards
c = Cards()
card_values = c.cards

from drawcards import chosen_cards, d, Drawcards

class Score:
  
  def __init__(self):
    self.total_score = 0
    self.number_of_ace = 0
  
  def calculate_score(self, chosen_cards, card_values):
    self.total_score = 0
    self.number_of_ace = 0
    for each_card in chosen_cards:
      self.value1 = each_card.split(":")[0]
      self.total_score += card_values[self.value1]
   
      if self.value1 == "Ace":
        self.number_of_ace += 1

    for a in range(self.number_of_ace):
        if self.total_score > 21:
           self.total_score -= 10   #Here, reducing total_score by 10 that means it's more than 21 i.e., by changing the Ace value from 11(initial value) to 1---11-1=10.
    return self.total_score
      

s = Score()
dealer_totalscore = s.calculate_score(d.dealer_card, card_values)
player_totalscore = s.calculate_score(d.player_card, card_values)

#print("DEALER'S SCORE:", dealer_totalscore)
#print("PLAYER'S SCORE:", player_totalscore)