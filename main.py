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
        self.did_bust = False
        self.take_turn = True
        self.aces_turned = 0

    def hit(self, card: Card):
        self.cards.append(card)
        if type(card.rank) is int:
            self.sum += card.rank
        elif card.rank != 'A':
            self.sum += 10
        else:
            self.sum += 11
            if self.sum > 21:
                self.turn_ace()
        if self.sum > 21:
            if self.can_turn_ace():
                self.turn_ace()
            else:
                self.did_bust = True
                self.take_turn = False
        if self.sum == 21:
            self.take_turn = False

    def count_aces(self):
        count = 0
        for card in self.cards:
            if card.rank == 'A':
                count += 1
        return count

    def can_turn_ace(self):
        return self.count_aces() > self.aces_turned

    def turn_ace(self):
        self.aces_turned += 1
        self.sum -= 10

    def stand(self):
        self.take_turn = False

    def visualize_hand(self):
        s = ''
        for card in self.cards:
            s += card.visualize_card()
            s += ' '
        s += f' ({self.sum})'
        if self.sum > 21:
            s += ' (BUST)'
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
            return super().visualize_hand()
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

    def player_choices(self):
        for i in range(self.hand_count):
            while self.hands[i].take_turn:
                move = input(f'what to do with hand {i + 1}')
                if move == 'h':
                    self.hands[i].hit(self.deck.draw_card())
                    print(self.hands[i].visualize_hand())
                if move == 's':
                    self.hands[i].stand()

    def open_dealer(self):
        self.dealer.hide_card = False
        while self.dealer.sum < 17:
            self.dealer.hit(self.deck.draw_card())
        print(f'dealer\'s hand: {self.dealer.visualize_hand()}')

    def print_result(self):
        s = ''
        for i in range(self.hand_count):
            status = ''
            if self.hands[i].did_bust:
                status = 'LOSS'
            elif self.dealer.did_bust:
                status = 'WIN'
            elif self.hands[i].sum > self.dealer.sum:
                status = 'WIN'
            elif self.hands[i].sum < self.dealer.sum:
                status = 'LOSS'
            elif self.hands[i].sum == self.dealer.sum:
                status = 'PUSH'

            s += f'hand {i + 1}: {status}\n'
        print(s)

    def print_board(self):
        print(f"dealer has: {self.dealer.visualize_hand()}")
        for i in range(self.hand_count):
            print(f"hand {i + 1}: {self.hands[i].visualize_hand()}")

    def play_round(self):
        self.initial_deal()
        self.player_choices()
        self.open_dealer()
        self.print_result()


game = Game(3)
game.play_round()
