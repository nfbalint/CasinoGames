import random
import time

class hand:
    def __init__(self, cards, value):
        self.cards = []
        self.value = 0

player_hand = hand([], 0)
dealer_hand = hand([], 0)

def greetings():
    print("Welcome to Blackjack!")
    time.sleep(1.5)
    print("Dealing cards...")
    print()

rank_values = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'J': 10,
    'Q': 10,
    'K': 10,
    'A': 11
}

def card_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append(f"{rank} of {suit}")
    return deck

def get_card(deck, current_hand):

    card = random.choice(deck)
    deck.remove(card)
    current_hand.cards.append(card)
    current_hand.value += rank_values[card.split()[0]]

    return current_hand.cards, current_hand.value

def output_hand(name, deck, current_hand):
    print(f"--- {name}'s Turn ---")
    print(f"{name}'s Hand: {current_hand.cards}")
    print(f"{name}'s Hand value: {current_hand.value}")
    print(f"Remaining cards in deck: {len(deck)}")
    print()


winner = None

def main():
    deck = card_deck()
    greetings()


    time.sleep(1.5)
    for _ in range(2):
        player = get_card(deck, player_hand)
    output_hand("Player", deck, player_hand)

    time.sleep(1.5)
    for _ in range(2):
        dealer = get_card(deck, dealer_hand)
    output_hand("Dealer", deck, dealer_hand)

    time.sleep(1.5)
    while player_hand.value < 21:
        
        if player_hand.cards[0] == player_hand.cards[1]:
            print("You have a pair! You can choose to split your hand.")
            split_choice = input("Do you want to split? (y/n): ").lower()
            if split_choice == 'y':
                print("Splitting hand...")
                time.sleep(1.5)
                hand1 = hand([player_hand.cards[0]], rank_values[player_hand.cards[0].split()[0]])
                hand2 = hand([player_hand.cards[1]], rank_values[player_hand.cards[1].split()[0]])

                output_hand("Player Hand 1", deck, hand1)
                output_hand("Player Hand 2", deck, hand2)

                # To be implemented: Logic for playing both hands separately after splitting
                print("Splitting logic is not implemented yet. Continuing with the original hand.")
                return

        choice = input(f"You're standing on: {player_hand.value}. Do you want to Hit or Stand? (h/s): \n").lower()
        if choice == 's':
            print("You chose to stand.")
            time.sleep(1.5)
            break
        elif choice == 'h':
            player = get_card(deck, player_hand)
            print("\nYou chose to hit.")
            time.sleep(1.5)
            print("Dealing card...")
            time.sleep(1.5)
            output_hand("Player", deck, player_hand)
            time.sleep(1.5)
        else:
            print("Invalid choice. Please enter 'h' to hit or 's' to stand.\n")
    

    if player_hand.value > 21:
        print("Player busts! Dealer wins.")
        winner = "Dealer"
        return


    print(f"Player stands on {player_hand.value}. Dealer's turn.")

    if dealer_hand.value < 21:
        while dealer_hand.value < player_hand.value:
            dealer = get_card(deck, dealer_hand)
            print("Dealer hits.")
            time.sleep(1.5)
            output_hand("Dealer", deck, dealer_hand)

    if dealer_hand.value > 21:
        print("Dealer busts! Player wins.")
        winner = "Player"
    elif dealer_hand.value > player_hand.value:
        print("Dealer wins!")
        winner = "Dealer"
    elif dealer_hand.value < player_hand.value:
        print("Player wins!")
        winner = "Player"
    else:
        print("It's a tie!")
        winner = "Tie"

main()