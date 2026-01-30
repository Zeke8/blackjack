#!/usr/bin/env python3
"""
Blackjack - A command-line card game.

Rules:
- Beat the dealer by getting closer to 21 without going over
- Face cards (J, Q, K) are worth 10
- Aces are worth 1 or 11 (whichever is better)
- Dealer must hit on 16 and stand on 17
- Blackjack (Ace + 10-value card) pays 3:2
"""

import random


SUITS = ['♠', '♥', '♦', '♣']
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank}{self.suit}"

    def value(self):
        if self.rank in ['J', 'Q', 'K']:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)


class Deck:
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in SUITS for rank in RANKS]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()


class Hand:
    def __init__(self):
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)

    def value(self):
        total = sum(card.value() for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == 'A')

        while total > 21 and aces:
            total -= 10
            aces -= 1

        return total

    def is_blackjack(self):
        return len(self.cards) == 2 and self.value() == 21

    def is_bust(self):
        return self.value() > 21

    def __str__(self):
        return ' '.join(str(card) for card in self.cards)


class BlackjackGame:
    def __init__(self):
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()
        self.bet = 0
        self.balance = 100

    def deal_initial_cards(self):
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal())
            self.dealer_hand.add_card(self.deck.deal())

    def display_hands(self, reveal_dealer=False):
        print("\n" + "=" * 40)
        if reveal_dealer:
            print(f"Dealer's hand: {self.dealer_hand} (Value: {self.dealer_hand.value()})")
        else:
            print(f"Dealer's hand: {self.dealer_hand.cards[0]} ??")
        print(f"Your hand:     {self.player_hand} (Value: {self.player_hand.value()})")
        print("=" * 40)

    def get_bet(self):
        while True:
            print(f"\nYour balance: ${self.balance}")
            try:
                bet = int(input("Enter your bet: $"))
                if bet <= 0:
                    print("Bet must be positive.")
                elif bet > self.balance:
                    print("You don't have enough money!")
                else:
                    self.bet = bet
                    return
            except ValueError:
                print("Please enter a valid number.")

    def player_turn(self):
        while True:
            self.display_hands()

            if self.player_hand.is_blackjack():
                print("Blackjack!")
                return

            if self.player_hand.is_bust():
                print("Bust! You went over 21.")
                return

            action = input("\n[H]it or [S]tand? ").strip().lower()

            if action in ['h', 'hit']:
                self.player_hand.add_card(self.deck.deal())
            elif action in ['s', 'stand']:
                return
            else:
                print("Invalid input. Enter 'h' to hit or 's' to stand.")

    def dealer_turn(self):
        print("\nDealer's turn...")
        self.display_hands(reveal_dealer=True)

        while self.dealer_hand.value() < 17:
            print("Dealer hits...")
            self.dealer_hand.add_card(self.deck.deal())
            self.display_hands(reveal_dealer=True)

        if self.dealer_hand.is_bust():
            print("Dealer busts!")

    def determine_winner(self):
        player_value = self.player_hand.value()
        dealer_value = self.dealer_hand.value()

        print("\n" + "=" * 40)
        print("RESULTS")
        print("=" * 40)

        if self.player_hand.is_bust():
            print("You lose!")
            self.balance -= self.bet
        elif self.dealer_hand.is_bust():
            print("You win!")
            self.balance += self.bet
        elif self.player_hand.is_blackjack() and not self.dealer_hand.is_blackjack():
            print("Blackjack! You win 3:2!")
            self.balance += int(self.bet * 1.5)
        elif self.dealer_hand.is_blackjack() and not self.player_hand.is_blackjack():
            print("Dealer has Blackjack! You lose!")
            self.balance -= self.bet
        elif player_value > dealer_value:
            print("You win!")
            self.balance += self.bet
        elif dealer_value > player_value:
            print("Dealer wins!")
            self.balance -= self.bet
        else:
            print("Push! It's a tie.")

        print(f"Your balance: ${self.balance}")

    def play_round(self):
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()

        self.get_bet()
        self.deal_initial_cards()

        self.player_turn()

        if not self.player_hand.is_bust():
            self.dealer_turn()

        self.determine_winner()

    def play(self):
        print("\n" + "=" * 40)
        print("   Welcome to Blackjack!")
        print("=" * 40)

        while self.balance > 0:
            self.play_round()

            if self.balance <= 0:
                print("\nYou're out of money! Game over.")
                break

            play_again = input("\nPlay another round? [Y/n] ").strip().lower()
            if play_again in ['n', 'no']:
                break

        print(f"\nThanks for playing! Final balance: ${self.balance}")


if __name__ == "__main__":
    game = BlackjackGame()
    game.play()
