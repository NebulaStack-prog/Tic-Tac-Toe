## Part 1. Main Document.

### 1. Title and Basic Information.

• **Name:** Tic Tac Toe.

• **Purpose:** Project No. 13. Product.

• **Project Phase:** Phase II.

• **Technology Stack:** Python, Pygame.

• **Project Status:** Fully completed.

### 2. Project Overview.

• The **Tic Tac Toe** project is a computer implementation of the classic Tic Tac Toe game, developed in Python using the Pygame library.

• The game is designed for two players who take turns placing Xs and Os on a 3×3 game board. The goal of each player is to be the first to place three of their symbols in a horizontal, vertical, or diagonal line.

• After one of the players wins, the corresponding winning combination is highlighted in green. If all cells are occupied and there is no winner, the game ends in a draw.

• The bottom section of the game window displays the current game status and a **"Restart"** button that allows the player to start a new game.

### 3. Clear Project Goals.

• Create a fully functional computer version of Tic Tac Toe.

• Implement a 3×3 game board.

• Implement alternating turns for two players.

• Implement mouse input for selecting a cell.

• Implement automatic detection of winning combinations.

• Implement draw detection when the entire game board is filled.

• Implement visual highlighting of the winning combination.

• Implement the ability to restart the game without closing the application.

• Create a simple and intuitive graphical interface using Pygame.

### 4. Project Components.

• 3×3 game board.

• Alternating turn system for players X and O.

• Mouse input handling.

• Selected-cell occupancy check.

• Winner detection system.

• Detection of all eight possible winning combinations.

• Draw detection system.

• Green highlighting of winning cells.

• Status line displaying the current turn.

• Player victory message.

• Draw message.

• **"Restart"** button.

• Restriction of game actions after the game ends.

• Game loop update rate — 60 FPS.

### 5. Usage Instructions.

• Before launching the game, make sure that Python and the **Pygame** library are installed.

• After launching, a **500×550 pixel** game window opens.

• The game board occupies the upper part of the window and is divided into 9 cells.

• At the beginning of the game, player **X** makes the first move.

• To make a move, click the left mouse button on an empty cell of the game board.

• After each move, the active player automatically switches: **X → O → X → O**.

• An occupied cell cannot be used again.

• To win, a player must place three identical symbols in one of the following combinations:

* horizontal line;
* vertical line;
* diagonal.

• After a victory, the game blocks further moves, and the cells of the winning combination are highlighted in green.

• If all nine cells are occupied and there is no winner, the message **"Draw!"** is displayed.

• To start a new game, click the **"Restart"** button at the bottom of the window.

## Part 2. Technical Document.

### 1. Development Goals.

• Implement the classic Tic Tac Toe mechanics without using ready-made game engines.

• Create a fully functional graphical interface using Pygame.

• Store the game board state in a two-dimensional array.

• Develop a separate system for checking winning combinations.

• Implement correct handling of the completed game state.

• Implement a simple mechanism for completely resetting the game state.

### 2. Technologies Used.

• **Programming Language:** Python.

• **Library:** Pygame — used to create the window, handle mouse events, render the game board, symbols, text, and interface elements.

• **Module:** sys — used to terminate the program.

### 3. Project Architecture.

• The project is implemented in a procedural style and consists of a single Python file.

• The game state is stored in global variables.

• The main logic is divided into several functions, each responsible for a specific part of the game.

• **draw_board()** — clears the screen, draws the game board, and displays Xs and Os.

• **check_winner()** — checks all possible winning combinations and determines the winner.

• **is_full()** — checks whether all cells of the game board are occupied.

• **reset()** — completely resets the current game state and returns the game to its initial state.

• **draw_status()** — displays the current turn, the result of the completed game, and the restart button.

• The main game loop handles events, updates the game state, renders the interface, and updates the screen.

### 4. Project Structure.

• The project consists of a single main source code file.

• At the beginning of the file, the following operations are performed:

• Importing the **pygame** and **sys** libraries.

• Initializing Pygame.

• Defining the window dimensions and graphics parameters.

• Defining the color palette.

• Creating the game window.

• Creating fonts.

• The main game state variables are then initialized:

• **board** — a 3×3 two-dimensional array containing the state of each cell.

• **player** — the current player, X or O.

• **game_over** — a flag indicating whether the game has ended.

• **winner** — the winner of the game.

• **win_cells** — a list of cells belonging to the winning combination.

• After that, the **draw_board(), check_winner(), is_full(), reset(), and draw_status()** functions are defined.

• At the end of the file, the main game loop is started and Pygame is properly terminated.

### 5. Key System Components.

• **Game Board** — represented as a two-dimensional list:

`board = [[''] * 3 for _ in range(3)]`

Each cell contains an empty string, `'x'`, or `'o'`.

• **Turn System** — the `player` variable stores the current player. After a successful move, its value switches between `'x'` and `'o'`.

• **Mouse Input** — the `pygame.MOUSEBUTTONDOWN` event is used to determine the cursor position. The coordinates are converted into row and column indices:

`row = y // size`

`col = x // size`

The game then checks whether the selected cell is empty.

• **Win Detection** — the `check_winner()` function contains eight possible winning lines: three horizontal, three vertical, and two diagonal.

• If the three cells of one line contain the same non-empty symbol, the `winner` variable is assigned the corresponding player, and the line itself is stored in `win_cells`.

• **Draw Detection** — the `is_full()` function iterates through all nine cells and checks whether each one is occupied.

• **Completed Game State** — after a victory or draw, the `game_over` variable becomes `True`. This prevents any further moves until the game is restarted.

• **Victory Highlighting** — cells contained in `win_cells` are rendered in green regardless of the original color of X or O.

• **Restart** — the `reset()` function creates a new empty board, sets player X as the first player, and clears the winner and winning combination information.

### 6. User Interface Implementation.

• The interface is fully implemented using Pygame.

• Window size: **500×550 pixels**.

• The game cell size is calculated automatically:

`size = width // 3`

which results in a cell size of approximately **166 pixels**.

• The game board has a light-colored background.

• The grid lines have a light purple color and a thickness of 4 pixels.

• Xs are displayed in blue and consist of two diagonal lines.

• Os are displayed in pink as circles.

• Winning Xs or Os change to green.

• The game status is displayed at the bottom of the window:

* **"Turn: X"**;
* **"Turn: O"**;
* **"X Wins!"**;
* **"O Wins!"**;
* **"Draw!"**.

• The **"Restart"** button is located in the bottom-right corner of the window and allows the current game to be reset.

### 7. Development Process.

• First, the basic Pygame configuration and a 500×550 pixel game window were created.

• Next, the 3×3 game board structure and its visual rendering were implemented.

• Mouse input handling and conversion of cursor coordinates into cell coordinates were then added.

• The alternating placement system for Xs and Os was implemented afterwards.

• Once the basic mechanics were complete, a function for checking winning combinations was created.

• A full-board check for detecting draws was then added.

• After that, visual highlighting of the winning combination was implemented.

• In the final stage, a status panel displaying the current game state and the **"Restart"** button was created.

• After the main functionality was completed, the game was tested for moves, winning combinations, draws, and game restarts.

### 8. Main Challenges and Solutions.

• **(1) Challenge:** correctly determining which cell the user selected with a mouse click.

**Solution:** cursor coordinates are converted into two-dimensional array indices using integer division of the `x` and `y` coordinates by the cell size.

• **(2) Challenge:** checking all possible winning combinations.

**Solution:** `check_winner()` contains a predefined list of eight winning lines. Each line contains the coordinates of its three corresponding cells.

• **(3) Challenge:** preventing the user from making further moves after the game has ended.

**Solution:** the `game_over` variable was introduced. Move processing is performed only when `game_over == False`.

• **(4) Challenge:** visually displaying the exact winning combination after a victory.

**Solution:** the coordinates of the winning cells are stored in `win_cells`. During rendering, each cell is checked against this list and colored green when necessary.

• **(5) Challenge:** completely clearing the game state when the restart button is pressed.

**Solution:** a separate `reset()` function was created to reset the game board, current player, winner, game-over state, and list of winning cells.

### 9. Current Project Limitations.

• The game is designed only for local interaction between two players.

• There is no artificial intelligence for playing against the computer.

• There is no scoring system across multiple games.

• There is no system for saving win and loss statistics.

### 10. Potential Improvements and Future Development.

• Add a mode for playing against the computer.

• Implement multiple AI difficulty levels.

• Add a scoring system across multiple games.

• Implement a main menu screen.

• Add a first-player selection option.

• Add the ability to choose the X or O symbol.
