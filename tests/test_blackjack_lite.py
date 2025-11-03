import unittest
import sys
import os

# Add the parent directory to the path so we can import the blackjack module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from blackjack.envs.blackjack_lite import BlackjackLite


class TestBlackjackLite(unittest.TestCase):
    
    def test_get_score_simple_cards(self):
        """Test getScore with simple number cards."""
        # Test with cards that don't include aces or face cards
        deck = [2, 5, 8]
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 15)
        
        deck = [3, 7]
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 10)
    
    def test_get_score_with_face_cards(self):
        """Test getScore with face cards (J, Q, K)."""
        # Face cards (11, 12, 13) should be worth 10
        deck = [11, 5]  # Jack + 5
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 15)
        
        deck = [12, 13]  # Queen + King
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 20)
        
        deck = [11, 12, 13]  # Jack + Queen + King
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, None)  # Over 21, should return None
    
    def test_get_score_with_ace_low(self):
        """Test getScore with ace counted as 1."""
        # Ace (1) + high cards where ace must be 1
        deck = [1, 10, 5]  # Ace + 10 + 5 = 16 (ace as 1)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 16)
        
        deck = [1, 9, 8]  # Ace + 9 + 8 = 18 (ace as 1)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 18)
    
    def test_get_score_with_ace_high(self):
        """Test getScore with ace counted as 11."""
        # Ace (1) + low cards where ace can be 11
        deck = [1, 5]  # Ace + 5 = 16 (ace as 11)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 16)
        
        deck = [1, 9]  # Ace + 9 = 20 (ace as 11)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 20)
        
        deck = [1, 10]  # Ace + 10 = 21 (ace as 11) - Blackjack!
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 21)
    
    def test_get_score_multiple_aces(self):
        """Test getScore with multiple aces."""
        # Multiple aces - only one can be high
        deck = [1, 1, 9]  # Two aces + 9 = 21 (one ace as 11, one as 1)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 21)
        
        deck = [1, 1, 1, 8]  # Three aces + 8 = 21 (one ace as 11, two as 1)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 21)
        
        deck = [1, 1, 5]  # Two aces + 5 = 17 (one ace as 11, one as 1)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 17)
    
    def test_get_score_bust(self):
        """Test getScore when hand busts (over 21)."""
        deck = [10, 8, 6]  # 24 - bust
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, None)
        
        deck = [11, 12, 13]  # 30 - bust with face cards
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, None)
        
        deck = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 10, 10]  # Many aces + two 10s
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, None)
    
    def test_get_score_exactly_21(self):
        """Test getScore when hand equals exactly 21."""
        deck = [10, 11]  # 10 + Jack = 20 (Jack is worth 10)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 20)
        
        deck = [7, 7, 7]  # 7 + 7 + 7 = 21
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 21)
        
        deck = [1, 10]  # Ace + 10 = 21 (blackjack)
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 21)
    
    def test_get_score_empty_deck(self):
        """Test getScore with empty deck."""
        deck = []
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 0)
    
    def test_get_score_single_card(self):
        """Test getScore with single cards."""
        # Single number card
        deck = [7]
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 7)
        
        # Single ace (should be 11)
        deck = [1]
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 11)
        
        # Single face card
        deck = [13]  # King
        score = BlackjackLite.getScore(deck)
        self.assertEqual(score, 10)
    
    def test_is_blackjack_true_cases(self):
        """Test isBlackJack returns True for valid blackjack hands."""
        # Ace + 10
        deck = [1, 10]
        self.assertTrue(BlackjackLite.isBlackJack(deck))
        
        # Ace + Jack
        deck = [1, 11]
        self.assertTrue(BlackjackLite.isBlackJack(deck))
        
        # Ace + Queen
        deck = [1, 12]
        self.assertTrue(BlackjackLite.isBlackJack(deck))
        
        # Ace + King
        deck = [1, 13]
        self.assertTrue(BlackjackLite.isBlackJack(deck))
        
        # 10 + Ace (order shouldn't matter)
        deck = [10, 1]
        self.assertTrue(BlackjackLite.isBlackJack(deck))
    
    def test_is_blackjack_false_cases(self):
        """Test isBlackJack returns False for non-blackjack hands."""
        # No ace
        deck = [10, 10]
        self.assertFalse(BlackjackLite.isBlackJack(deck))
        
        # Ace but not 2 cards
        deck = [1, 5, 5]
        self.assertFalse(BlackjackLite.isBlackJack(deck))
        
        # Ace but with low card
        deck = [1, 9]
        self.assertFalse(BlackjackLite.isBlackJack(deck))
        
        # Single card (even if ace)
        deck = [1]
        self.assertFalse(BlackjackLite.isBlackJack(deck))
        
        # Empty deck
        deck = []
        self.assertFalse(BlackjackLite.isBlackJack(deck))
        
        # Two aces
        deck = [1, 1]
        self.assertFalse(BlackjackLite.isBlackJack(deck))
    
    def test_blackjack_lite_initialization(self):
        """Test that BlackjackLite can be initialized."""
        env = BlackjackLite()
        self.assertIsNotNone(env)
        self.assertIsNotNone(env.action_space)
        self.assertIsNotNone(env.observation_space)
    
    def test_cards_class_variable(self):
        """Test that the cards class variable is set correctly."""
        expected_cards = [i + 1 for i in range(13)]
        self.assertEqual(BlackjackLite.cards, expected_cards)
        self.assertEqual(BlackjackLite.cards, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])


if __name__ == '__main__':
    unittest.main()