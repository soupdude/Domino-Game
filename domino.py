import random

"""
Simple Domino Game in Python
This game will be a single player game where the player plays against 4 computer opponents
28 card game 0-28 pieces
"""

Pieces = [(i, j ) for i in range (0, 7) for j in range (i, 7)]
Board = []


def shuffle_and_deal():
    """
    Shuffles the pieces and deals 7 pieces to the player and 7 pieces to each of the 3 computer opponents.
    Returns the player's hand and a list of computer hands.
    """
    random.shuffle(Pieces)
    player_hand = Pieces[:7]
    
    computer_hands = [Pieces[7:14], Pieces[14:21], Pieces[21:28]]
    return player_hand, computer_hands

def display_hand(hand):
    print("Your hand:")
    for index, piece in enumerate(hand):
        print(f"{index}: {piece}")

def play_piece(hand):
    """
    Allows the player to play a piece from their hand onto the board.
    Special rule: if the board is empty, ANY piece may be played.
    """
    while True:
        piece_index = input("Select the index of the piece to play: ")

        # convert user input to an integer safely
        try:
            piece_index = int(piece_index)
        except:
            print("Please enter a number.")
            continue

        if piece_index < 0 or piece_index >= len(hand):
            print("Invalid index. Try again.")
            continue

        piece = hand[piece_index]

        # -------------------------------------------
        # FIRST MOVE: board is empty
        # -------------------------------------------
        if len(Board) == 0:
            Board.append(hand.pop(piece_index))
            return True

        # -------------------------------------------
        # NORMAL MOVE: match left or right side
        # -------------------------------------------
        # Left side match
        if piece[1] == Board[0][0]:
            Board.insert(0, hand.pop(piece_index))
            return True

        if piece[0] == Board[0][0]:
            # flip to match
            Board.insert(0, (piece[1], piece[0]))
            hand.pop(piece_index)
            return True

        # Right side match
        if piece[0] == Board[-1][1]:
            Board.append(hand.pop(piece_index))
            return True

        if piece[1] == Board[-1][1]:
            Board.append((piece[1], piece[0]))
            hand.pop(piece_index)
            return True

        print("Invalid card. Try again.")


def computer_play(hand):
    """
    Computer attempts to play a valid piece from its hand.
    Handles the first move and normal matching.
    Returns True if a piece is played, otherwise None.
    """

    # If board is empty, play first piece
    if len(Board) == 0:
        Board.append(hand.pop(0))
        return True

    left = Board[0][0]
    right = Board[-1][1]

    for i, piece in enumerate(hand):

        # match left
        if piece[1] == left:
            Board.insert(0, hand.pop(i))
            return True
        if piece[0] == left:
            Board.insert(0, (piece[1], piece[0]))
            hand.pop(i)
            return True

        # match right
        if piece[0] == right:
            Board.append(hand.pop(i))
            return True
        if piece[1] == right:
            Board.append((piece[1], piece[0]))
            hand.pop(i)
            return True

    return None

def board_display(board):
    print("Current board:")
    for piece in board:
        print(piece, end=" ")
    print()

def main():
    player_hand, computer_hands = shuffle_and_deal()

    player_hand_length = len(player_hand)
    computer_hands_lengths = [len(hand) for hand in computer_hands]

    board_display(Board)
    display_hand(player_hand)

    game_over = False

    while not game_over:

        # Player's turn
        played = play_piece(player_hand)
        if played is not None:
            player_hand_length -= 1
            print(f"You played a piece. Remaining pieces: {player_hand_length}")
            board_display(Board)

            if player_hand_length == 0:
                print("You win!")
                break
        else:
            print("You cannot play any piece. Skipping turn.")

        # Computer turns
        for i, comp_hand in enumerate(computer_hands):
            played = computer_play(comp_hand)

            if played is not None:
                computer_hands_lengths[i] -= 1
                print(f"Computer {i+1} played a piece.")
                board_display(Board)

                if computer_hands_lengths[i] == 0:
                    print(f"Computer {i+1} wins!")
                    return
            else:
                print(f"Computer {i+1} cannot play any piece. Skipping turn.")

        display_hand(player_hand)

if __name__ == "__main__":
    main()