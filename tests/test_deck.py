import unittest
import sys
import os

# Add the parent directory to the path so we can import the blackjack module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from blackjack.envs.Deck import Deck


class TestDeck(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.deck = Deck()
    
    def test_deck_initialization_single_deck(self):
        """Test that a single deck is initialized correctly."""
        deck = Deck(num_decks=1)
        # Standard deck has 52 cards (13 ranks * 4 suits)
        self.assertEqual(len(deck.deck), 52)
        self.assertEqual(deck._drawn, 0)
    
    def test_deck_initialization_multiple_decks(self):
        """Test that multiple decks are initialized correctly."""
        deck = Deck(num_decks=3)
        # 3 decks should have 156 cards
        self.assertEqual(len(deck.deck), 156)
        self.assertEqual(deck._drawn, 0)
    
    def test_deck_initialization_default(self):
        """Test that default initialization creates one deck."""
        deck = Deck()
        self.assertEqual(len(deck.deck), 52)
    
    def test_standard_deck_structure(self):
        """Test that the standard deck has correct structure."""
        # Should have 13 ranks (0-12) and 4 suits (0-3)
        expected_cards = [(i, j) for i in range(13) for j in range(4)]
        self.assertEqual(len(Deck.standard), 52)
        self.assertEqual(set(Deck.standard), set(expected_cards))
    
    def test_shuffle(self):
        """Test that shuffle changes the order of cards."""
        deck1 = Deck()
        deck2 = Deck()
        
        # Get original order
        original_order = deck1.deck.copy()
        
        # Shuffle one deck
        deck1.shuffle()
        
        # After shuffle, order should likely be different
        # Note: There's a tiny chance they could be the same, but very unlikely
        # We'll test this by checking if at least some positions changed
        differences = sum(1 for i, (a, b) in enumerate(zip(original_order, deck1.deck)) if a != b)
        self.assertGreater(differences, 0, "Shuffle should change card order")
    
    def test_draw_card(self):
        """Test drawing a single card."""
        deck = Deck()
        initial_size = len(deck.deck)
        
        card = deck.drawCard()
        
        # Should return a tuple (rank, suit)
        self.assertIsInstance(card, tuple)
        self.assertEqual(len(card), 2)
        self.assertIn(card[0], range(13))  # rank should be 0-12
        self.assertIn(card[1], range(4))   # suit should be 0-3
        
        # Deck should be one card smaller
        self.assertEqual(len(deck.deck), initial_size - 1)
    
    def test_draw_value(self):
        """Test drawing just the value (rank) of a card."""
        deck = Deck()
        initial_size = len(deck.deck)
        
        value = deck.drawValue()
        
        # Should return just the rank (integer)
        self.assertIsInstance(value, int)
        self.assertIn(value, range(13))
        
        # Deck should be one card smaller
        self.assertEqual(len(deck.deck), initial_size - 1)
    
    def test_draw_n_cards(self):
        """Test drawing multiple cards at once."""
        deck = Deck()
        initial_size = len(deck.deck)
        n = 5
        
        cards = deck.drawNCards(n)
        
        # Should return a list of n cards
        self.assertIsInstance(cards, list)
        self.assertEqual(len(cards), n)
        
        # Each card should be a tuple
        for card in cards:
            self.assertIsInstance(card, tuple)
            self.assertEqual(len(card), 2)
            self.assertIn(card[0], range(13))
            self.assertIn(card[1], range(4))
        
        # Deck should be n cards smaller
        self.assertEqual(len(deck.deck), initial_size - n)
    
    def test_draw_n_cards_empty_list(self):
        """Test drawing zero cards."""
        deck = Deck()
        initial_size = len(deck.deck)
        
        cards = deck.drawNCards(0)
        
        self.assertEqual(cards, [])
        self.assertEqual(len(deck.deck), initial_size)
    
    def test_draw_all_cards(self):
        """Test that we can draw all cards from the deck."""
        deck = Deck()
        initial_size = len(deck.deck)
        
        # Draw all cards one by one
        drawn_cards = []
        while len(deck.deck) > 0:
            drawn_cards.append(deck.drawCard())
        
        # Should have drawn all cards
        self.assertEqual(len(drawn_cards), initial_size)
        self.assertEqual(len(deck.deck), 0)
    
    def test_draw_from_empty_deck_raises_error(self):
        """Test that drawing from an empty deck raises an IndexError."""
        deck = Deck()
        
        # Empty the deck
        while len(deck.deck) > 0:
            deck.drawCard()
        
        # Now trying to draw should raise an error
        with self.assertRaises(IndexError):
            deck.drawCard()
        
        with self.assertRaises(IndexError):
            deck.drawValue()
        
        with self.assertRaises(IndexError):
            deck.drawNCards(1)
    
    def test_multiple_deck_has_duplicates(self):
        """Test that multiple decks contain duplicate cards."""
        deck = Deck(num_decks=2)
        
        # Draw all cards and count occurrences
        card_counts = {}
        while len(deck.deck) > 0:
            card = deck.drawCard()
            card_counts[card] = card_counts.get(card, 0) + 1
        
        # Each card should appear exactly twice
        for count in card_counts.values():
            self.assertEqual(count, 2)
        
        # Should have 52 unique cards
        self.assertEqual(len(card_counts), 52)


if __name__ == '__main__':
    unittest.main()