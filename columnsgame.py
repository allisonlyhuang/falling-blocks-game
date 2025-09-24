import random

class ColumnsGame():
    def __init__(self):
        self._rows = 13
        self._columns = 6

        self._gameboard = self._start_game()
        self._faller = [-1, -2, []]
        #               ^column number, row number, jewel list

        # Stores any matches that should be popped after matching
        self._matches = []

        # Reflects the current gamestate, turns False if game is over
        self._gamerunning = True

        self._score = 0


    def handle_keyboard_input(self, keyboard_input: str = "") -> None:
        '''Function takes in the keyboard input and updates the game
           Returns Nothing'''
        self.update_game(keyboard_input)
    
    def update_game(self, keyboard_input: str) -> None:
        '''Function updates the board depending on the keyboard input
           Returns Nothing'''
        if self._faller[0] == -1: # Faller doesn't exist
            # If there are matches still
            if self._matches != []:
                self.clear_matches()
                # Check for more matches
                self._update_matches()
            # If there are no matches, then create the new faller
            else:
                self.create_faller()

        elif self._faller[0] != -1: # Faller is falling
            # Move faller as per user input 
            next_move = self.change_to_valid_command(keyboard_input)
            self.process_faller(next_move)
            # If faller is at the bottom most row, change its walls into freeze mode
            self.change_into_faller()

        if self._faller[0] == -1 and self.check_if_game_over(): # If Faller is frozen, check if game is over
            self._gamerunning = False


    def create_faller(self) -> None:
        '''Function creates a faller and updates faller variable and gameboard to match
           Returns Nothing'''
        self._faller[0] = self._generate_random_column_number()
        self._faller[1] = -1
        self._faller[2] = self._generate_random_jewel_faller()

        # Updates the game gameboard based on faller
        for x in reversed(range(3)):
            self._gameboard[x][self._faller[0]] = self._faller[2][x]

            
    def change_to_valid_command(self, next_move: str)-> str:
        '''Function changes invalid commands to P (move = "P" for pass) or '' (move = '' for fall)
           Returns a valid command as a string'''
        
        move = next_move
        # If user wants to rotate a nonexistent faller
        if move == "R":
            if self._faller[0] == -1:
                return ""
        # If user wants to move the faller
        elif move == ">":
            # If faller does not exist
            if self._faller[0] == -1:
                return ""
            # If faller is already in the right most column
            if not self._is_valid_column_number(self._faller[0] + 1):
                return "P"
            # If the three spaces next to faller are not empty
            if self._gameboard[self._faller[1] + 3][self._faller[0] + 1] != "   " or \
               self._gameboard[self._faller[1] + 2][self._faller[0] + 1] != "   " or \
               self._gameboard[self._faller[1] + 1][self._faller[0] + 1] != "   ":
                return "P"
        elif move == "<":
            # If faller does not exist
            if self._faller[0] == -1:
                return ""
            # If faller is already in the left most column
            if not self._is_valid_column_number(self._faller[0] - 1):
                return "P"
            # If the three spaces next to faller are not empty
            if self._gameboard[self._faller[1] + 3][self._faller[0] - 1] != "   " or \
               self._gameboard[self._faller[1] + 2][self._faller[0] - 1] != "   " or \
               self._gameboard[self._faller[1] + 1][self._faller[0] - 1] != "   ":
                return "P"
        return move


    def process_faller(self, move: str) -> None:
        '''Function moves faller based off input and updates the gameboard
           Returns Nothing'''
        if move == "P":
            return None
        if move == "":
            # If the row under faller is not empty, faller freezes
            if not self._is_valid_row_number(self._faller[1] + 4) or self._gameboard[self._faller[1] + 4][self._faller[0]] != "   ":
                self.freeze_faller()
                return None
            # If the row under faller is empty, faller drops down one more
            if self._gameboard[self._faller[1] + 4][self._faller[0]] == "   ":
                for x in reversed(range(-2, 1)):
                    self._gameboard[self._faller[1] + 4 + x][self._faller[0]] = self._gameboard[self._faller[1] + 3 + x][self._faller[0]]
                    self._gameboard[self._faller[1] + 3 + x][self._faller[0]] = "   "
                self._faller[1] = self._faller[1] + 1
        elif move == "R":
            bottom_jewel = self._gameboard[self._faller[1] + 3][self._faller[0]]
            for x in reversed(range(-2, 0)):
                self._gameboard[self._faller[1] + 4 + x][self._faller[0]] = self._gameboard[self._faller[1] + 3 + x][self._faller[0]]
                self._gameboard[self._faller[1] + 3 + x][self._faller[0]] = "   "
            self._gameboard[self._faller[1] + 1][self._faller[0]] = bottom_jewel
        elif move == ">":
            for x in reversed(range(-2, 1)):
                self._gameboard[self._faller[1] + 3 + x][self._faller[0] + 1] = self._gameboard[self._faller[1]+ 3 + x][self._faller[0]]
                self._gameboard[self._faller[1]+ 3 + x][self._faller[0]] = "   "
            self._faller[0] = self._faller[0] + 1
        elif move == "<":
            for x in reversed(range(-2, 1)):
                self._gameboard[self._faller[1] + 3 + x][self._faller[0] - 1] = self._gameboard[self._faller[1]+ 3 + x][self._faller[0]]
                self._gameboard[self._faller[1]+ 3 + x][self._faller[0]] = "   "
            self._faller[0] = self._faller[0] - 1


    def change_into_faller(self) -> None:
        '''Function changes the faller walls from [] to || if faller has fallen
           Returns Nothing'''
        # If faller is at the last row or the row under the faller is not empty
        if not self._is_valid_row_number(self._faller[1] + 4) or self._gameboard[self._faller[1] + 4][self._faller[0]] != "   ":
            for x in reversed(range(-2, 1)):
                # Change the faller walls
                self._gameboard[self._faller[1] + 3 + x][self._faller[0]] = self._gameboard[self._faller[1] + 3 + x][self._faller[0]].replace("[", "|").replace("]", "|")


    def freeze_faller(self) -> None:
        '''Function removes faller walls || when faller freezes if faller at the bottom
           Returns Nothing'''
        for x in reversed(range(-2, 1)):
            self._gameboard[self._faller[1] + 3 + x][self._faller[0]] = self._gameboard[self._faller[1] + 3 + x][self._faller[0]].replace("|", " ")
        self._reset_faller()
        self._update_matches()

    
    def clear_matches(self) -> None:
        # Pop the matches jewels and replace the jewel with an empty display on the gameboard
        for match in self._matches:
            self._score += 100
            self._gameboard[match[0]][match[1]] = "   "
        # Implement gravity from any of the empty spaces made from popping matches
        self._refresh_gameboard()
        self._update_matches()


    def check_if_game_over(self) -> bool:
        '''Function checks if game is over
           Returns True if game is over and False if not'''
        
        # checks if there is a token outside the game column (column is full)
        for col in range(self._columns):
            if self._check_if_column_is_full(col):
                    return True
                
        # checks if gameboard is full
        if self._check_if_game_gameboard_full():
            return True
        
        return False
    

    ### HIDDEN FUNCTIONS ###
    def _start_game(self) -> list[list[str]]:
        '''Creates the gameboard given inputs'''

        gameboard = [["   "] * self._columns for x in range(self._rows + 3)]
        #                  Creating three empty rows to store the faller ^
        
        return gameboard
        

    def _refresh_gameboard(self) -> None:
        '''Function implements game gravity - brings jewels down to the lowest row
           Returns Nothing'''
        for col in range(len(self._gameboard[0])):  # Iterate over each column
            # Collect all tokens in the current column
            jewels = [self._gameboard[row][col] for row in range(len(self._gameboard)) if self._gameboard[row][col] != "   "]
            
            # Reset the column to "   "
            for row in range(len(self._gameboard)):
                self._gameboard[row][col] = "   "
            
            # Place the tokens at the bottom of the column
            for i, jewel in enumerate(reversed(jewels)):
                self._gameboard[len(self._gameboard) - 1 - i][col] = jewel
        

    def _find_empty_space(self, gameboard: list[list[str]], col: int) -> tuple[int, int]:
        '''Function finds empty space to first create the game gameboard
           Returns the empty space as a tupke of coordinates'''
        # Searches through the gameboard in reverse, bottom row first
        for row in reversed(range(len(gameboard))):    
            if gameboard[row][col] == "   ":
                return row, col
        return row, col
    

    def _check_if_match(self, row: int, col: int) -> tuple[bool, int, int]:
        '''Function checks if there's a three-in-a-row in all eight directions
           Returns True if there is a match, along with rowdelta and coldelta (direction)'''
        directions = [
        (0, 1),  
        (1, 1),  
        (1, 0),  
        (1, -1),
        (0, -1), 
        (-1, -1),
        (-1, 0), 
        (-1, 1)  
        ]

        # Loops through all eight directions
        for rowdelta, coldelta in directions:
            # If there is a match, returns True and the direction of the match
            if self._three_in_a_row(row, col, rowdelta, coldelta):
                return True, rowdelta, coldelta
        
        # Default return statement
        return False, 0, 0
        

    def _three_in_a_row(self, row: int, col: int, rowdelta: int, coldelta: int) -> bool:
        '''Function checks if there is a match given a space (row, col) and a direction (rowdelta, coldelta)
           Returns True if there is a match, false if there is not'''
        # Starting jewel of the space getting checked
        start_cell = self._gameboard[row][col]

        # If there is no jewel, there cannot be a match
        if start_cell == "   ":
            return False

        # Checking the next three jewels with the input (row, col) space as origin
        for i in range(1, 3):
            # Delta indicates direction
            new_col = col + coldelta * i
            new_row = row + rowdelta * i

            # If the space being checked is invalid, there cannot be a match
            if not self._is_valid_column_number(new_col) or not self._is_valid_row_number(new_row):
                return False

            # If the space being checked does not match the jewel of the origin space, there cannot be a match
            if self._gameboard[new_row][new_col] != start_cell:
                return False
        # If all statements (valid rows/columns and all three jewels are the same) are true, return True
        return True
        

    def _is_valid_column_number(self, col: int) -> bool:
        '''Function checks if the given column index is valid
           Returns True if so, False if not'''
        return 0 <= col < self._columns


    def _is_valid_row_number(self, row: int) -> bool:
        '''Function checks if the given row index is valid
           Returns True if so, False if not'''
        return 0 <= row < len(self._gameboard)


    def _check_if_column_is_full(self, col: int) -> bool:
        '''Function checks if column is full
           Returns True if game is over and False if not'''
        if self._gameboard[len(self._gameboard) - self._rows][col] != "   ":
            if self._gameboard[len(self._gameboard) - self._rows - 1][col] != "   ":
                return True
        return False


    def _check_if_game_gameboard_full(self) -> bool:
        '''Function checks if the gameboard is full
           Returns True if so, False if not'''
        for row in range(len(self._gameboard) - self._rows, len(self._gameboard)):
            if "   " in self._gameboard[row]:
                return False
        return True


    def _reset_faller(self) -> None:
        '''Function resets faller to a state of no faller
           Returns Nothing'''
        self._faller[0] = -1
        self._faller[1] = -2
        self._faller[2] = []


    def _generate_random_column_number(self) -> int:
        '''Function generates a random column number based on valid columns
           Returns an int (column number)'''
        columns = list()

        for column in range(0, self._columns):
            # If column is not full, add it to possible columns
            if not self._check_if_column_is_full(column):
                columns.append(column)

        return random.choice(columns)
        

    def _generate_random_jewel_faller(self) -> list[str]:
        '''Function generates a list of jewels for the faller
           Returns a list of strings (jewels)'''
        jewels = ['S', 'T', 'U', 'V', 'X', 'Y', 'Z']
        return f'[{random.choice(jewels)}]', f'[{random.choice(jewels)}]', f'[{random.choice(jewels)}]'
    

    def _update_matches(self) -> None:
        '''Function checks if there are matches. If there are, it updates the ColumnsGame._matches status
           Returns Nothing'''
        matched_jewels = set()
        finding_matches = True
        found_matches = False

        while finding_matches:
            for row in range(len(self._gameboard)):
                for col in range(len(self._gameboard[0])):
                    matched, y_direction, x_direction = self._check_if_match(row, col)
                    # If there is a three-in-a-row match
                    if matched:
                        # We have found matches
                        found_matches = True
                        # Add the matched jewels into a set (to avoid duplicates from multiple matches)
                        for i in range(0, 3):
                            matched_jewels.add((row + y_direction * i, col + x_direction * i))
                    else:
                        finding_matches = False

        # Change all the matched jewels display 
        for match in matched_jewels:
            self._gameboard[match[0]][match[1]] = f'*{self._gameboard[match[0]][match[1]][1:2]}*'
        
        # If there are found matches, update the class 
        if found_matches:
            self._matches = matched_jewels
        else:
            self._matches = []