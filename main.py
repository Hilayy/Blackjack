# Add live odds, make it a training game
# Using earning coins and marketplace?
import random


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.dict = {'S': '\u2660', 'H': '\u2665', 'D': '\u2666', 'C': '\u2663'}

    def visualize_card(self):
        return str(self.rank) + self.dict[self.suit]


class Cards:
    def __init__(self, decks=1):
        self.cards = [Card(x, y) for x in ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K'] for y in
                      ['S', 'C', 'H', 'D'] * decks]
        self.card_count = 52 * decks
        self.shuffle_deck()

    def shuffle_deck(self):
        shuffled = []
        count = self.card_count
        while count > 0:
            card = self.cards.pop(random.randint(0, count - 1))
            shuffled.append(card)
            count -= 1
        self.cards = shuffled

    def draw_card(self):
        card = self.cards.pop(random.randint(0, self.card_count - 1))
        self.card_count -= 1
        return card


class Hand:
    def __init__(self):
        self.cards = []
        self.sum = 0
        self.status = None

    def hit(self, card: Card):
        self.cards.append(card)
        if type(card.rank) is int:
            self.sum += card.rank
        elif card.rank != 'A':
            self.sum += 10
        else:
            self.sum += 11
            if self.sum > 21:
                self.sum -= 10

    def visualize_hand(self):
        s = ''
        for card in self.cards:
            s += card.visualize_card()
            s += ' '
        return s


class PlayerHand(Hand):
    def __init__(self):
        super().__init__()


class DealerHand(Hand):
    def __init__(self):
        super().__init__()
        self.hide_card = True

    def visualize_hand(self):
        if self.hide_card is False:
            super().visualize_hand()
        else:
            return self.cards[0].visualize_card() + " \u2588 \u2588"


class Game:
    def __init__(self, hand_count=1):
        self.deck = Cards(decks=1)
        self.hands = [PlayerHand() for _ in range(hand_count)]
        self.hand_count = hand_count
        self.dealer = DealerHand()

    def initial_deal(self):
        for _ in range(2):
            for i in range(self.hand_count):
                self.hands[i].hit(self.deck.draw_card())
            self.dealer.hit(self.deck.draw_card())
        self.print_board()

    def print_board(self):
        print(f"dealer has: {self.dealer.visualize_hand()}")
        for i in range(self.hand_count):
            print(f"hand {i + 1}: {self.hands[i].visualize_hand()}")


game = Game(2)
game.initial_deal()
