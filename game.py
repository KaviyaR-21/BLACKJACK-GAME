from cardsdeck import after_shuffled_cards, Cards


from drawcards import chosen_cards, d, Drawcards


from score import card_values, s, Score

class GameLogic:

 def __init__(self):
    self.total_amount = 2000
    
    #creating cardsdeck attribute
    self.c = Cards()
    self.before_shuffling_cards = self.c.deck_of_cards()
    self.after_shuffled_cards = self.c.shuffle_all_cards()
    self.card_values = self.c.cards

    #creating drawcards attribute
    self.d = Drawcards()
    self.chosen_cards = self.d.choose_cards_from_deck()
    self.d.deal_cards(chosen_cards)
    
    #creating score attribute
    self.s = Score()
    self.dealer_totalscore = self.s.calculate_score(d.dealer_card, self.card_values) 
    self.player_totalscore = self.s.calculate_score(d.player_card, self.card_values)

   
 def game(self):
   
    print("Let's start the Game!")

    while True:
     self.bet_money = int(input("Enter the bet amount:"))
     if self.bet_money >= self.total_amount:
       print("YOUR BET MONEY SHOULD BE LOWER THAN THE TOTAL AMOUNT.")
     elif self.bet_money == 0:
       print("YOUR BET MONEY SHOULD BE GREATER THAN ZERO.")
     else:
       break

    print("AFTER CARDS ARE SHUFFLED!!!\n")

     
    #Initial cards and score of player are shown here
    print("CARDS IN PLAYER'S HAND:",self.d.player_card)
    print("PLAYER'S SCORE:", self.player_totalscore,"\n")

    #one card of dealer is shown here
    print("CARDS IN DEALER'S HAND:",[self.d.dealer_card[0]])
    print("DEALER'S SCORE:", self.dealer_totalscore,"\n")
       
    if self.player_totalscore == 21 and self.dealer_totalscore == 21:
      print("IT'S A TIE!!")
      print("NO MONEY GAIN OR LOST---AMOUNT :{self.total_amount} rupees") 
      return
   
    while self.player_totalscore < 21:
       self.nxt_turn = input("DO YOU WANT TO HIT OR STAND?").upper()
     
       if self.nxt_turn == "HIT":
          self.d.player_card.append(self.after_shuffled_cards.pop())
          self.player_totalscore = self.s.calculate_score(self.d.player_card, self.card_values)
          print("CARDS IN PLAYER'S HAND:",self.d.player_card,"\n")
          print("PLAYER'S SCORE:", self.player_totalscore)
      

          if self.player_totalscore > 21:
            print("PLAYER BUSTED! DEALER WINS!!!")
            self.total_amount -= self.bet_money
            print(f"UPDATED AMOUNT(in rupees): {self.total_amount} rupees")
            print("THANKS FOR PLAYING!!")
            return

          elif self.player_totalscore == 21:
            print("PLAYER WINS!!!")
            self.total_amount += self.bet_money
            print(f"UPDATED AMOUNT(in rupees): {self.total_amount} rupees")
            print("THANKS FOR PLAYING!!") 
            return
       
       elif self.nxt_turn == "STAND":
           print("GO FOR DEALER'S TURN")
           
           print("CARDS IN DEALER'S HAND:",self.d.dealer_card)
           self.dealer_totalscore = self.s.calculate_score(self.d.dealer_card, self.card_values) 
           print("DEALER'S SCORE:", self.dealer_totalscore)
      
       
           while self.dealer_totalscore < 17:
             self.d.dealer_card.append(self.after_shuffled_cards.pop())
             print("CARDS IN DEALER'S HAND:",self.d.dealer_card)
             self.dealer_totalscore = self.s.calculate_score(self.d.dealer_card,self.card_values) 
             print("DEALER'S SCORE:", self.dealer_totalscore)
       
           #After dealer's turn, final comparison
           if self.dealer_totalscore > 21:
             print("DEALER BUSTED! PLAYER WINS!!!")
             self.total_amount += self.bet_money
                            
           elif self.dealer_totalscore == 21:
              print("DEALER WINS!!!")
              self.total_amount -= self.bet_money
                          
           elif self.dealer_totalscore > self.player_totalscore:
              print("DEALER WINS!!!") 
              self.total_amount -= self.bet_money

           elif self.dealer_totalscore < self.player_totalscore:
              print("PLAYER WINS!!!") 
              self.total_amount += self.bet_money

           else:
              print("IT'S A TIE!!")

           print(f"UPDATED AMOUNT(in rupees): {self.total_amount} rupees")
           print("THANKS FOR PLAYING!!")
           return

       else:
           print("PLEASE ENTER A VALID INPUT - HIT/STAND")
        
g = GameLogic()
g.game()

