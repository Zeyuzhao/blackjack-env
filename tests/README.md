# Tests for Blackjack Environment

This directory contains comprehensive unit tests for the blackjack environment.

## Test Coverage

### `test_deck.py`
Tests for the `Deck` class in `blackjack/envs/Deck.py`:
- Deck initialization (single and multiple decks)
- Card drawing operations (`drawCard`, `drawValue`, `drawNCards`)
- Shuffle functionality
- Edge cases (empty deck, drawing all cards)
- Deck structure validation

### `test_blackjack_lite.py`
Tests for the `BlackjackLite` class in `blackjack/envs/blackjack_lite.py`:
- Score calculation with various card combinations
- Ace handling (high/low value logic)
- Face card handling (J, Q, K worth 10 points)
- Blackjack detection
- Edge cases (empty hands, busts, exactly 21)
- Class initialization

## Running Tests

### Option 1: Using the test runner script
```bash
python run_tests.py
```

### Option 2: Using unittest directly
```bash
python -m unittest discover tests -v
```

### Option 3: Running individual test files
```bash
python -m unittest tests.test_deck -v
python -m unittest tests.test_blackjack_lite -v
```

## Test Statistics

- **Total Tests**: 25
- **Deck Tests**: 12
- **BlackjackLite Tests**: 13
- **Coverage**: Comprehensive coverage of all public methods and edge cases

## Dependencies

The tests require:
- Python 3.6+
- gym (for the BlackjackLite environment)
- numpy (dependency of gym)

Install dependencies with:
```bash
pip install gym numpy
```