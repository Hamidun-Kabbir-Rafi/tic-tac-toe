#python
import tkinter as tk
import random
import json
import os

# Sound works on Windows
try:
    import winsound
    SOUND_AVAILABLE = True
except ImportError:
    SOUND_AVAILABLE = False


# ==================================================
# MAIN WINDOW
# ==================================================

window = tk.Tk()

window.title("Tic Tac Toe")

window.geometry("500x620")

window.resizable(False, False)


# ==================================================
# GAME VARIABLES
# ==================================================

board = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]

buttons = []


current_player = "X"
starting_player = "X"

game_running = False

game_mode = ""

difficulty = "Easy"

human_player = "X"
computer_player = "O"


# Scores for current session

x_score = 0
o_score = 0
draw_score = 0


# ==================================================
# SETTINGS VARIABLES
# ==================================================

sound_enabled = True

current_theme = "Light"


# Timer

timer_enabled = True

time_limit = 10

time_left = 10

timer_id = None


# ==================================================
# THEMES
# ==================================================

themes = {

    "Light": {

        "background": "light blue",

        "button": "light green",

        "text": "black",

        "board_button": "white"

    },


    "Dark": {

        "background": "#202020",

        "button": "#444444",

        "text": "white",

        "board_button": "#303030"

    },


    "Neon": {

        "background": "#111111",

        "button": "#00ff88",

        "text": "#00ff88",

        "board_button": "#222222"

    }

}


# ==================================================
# STATISTICS
# ==================================================

STATS_FILE = "tic_tac_toe_stats.json"


stats = {

    "games_played": 0,

    "x_wins": 0,

    "o_wins": 0,

    "draws": 0,

    "human_wins": 0,

    "bot_wins": 0

}


# ==================================================
# SAVE STATISTICS
# ==================================================

def save_stats():

    with open(
        STATS_FILE,
        "w"
    ) as file:

        json.dump(
            stats,
            file,
            indent=4
        )


# ==================================================
# LOAD STATISTICS
# ==================================================

def load_stats():

    global stats

    if not os.path.exists(
        STATS_FILE
    ):

        save_stats()

        return


    try:

        with open(
            STATS_FILE,
            "r"
        ) as file:

            loaded_stats = json.load(
                file
            )


            for key in stats:

                if key in loaded_stats:

                    stats[key] = loaded_stats[key]


    except Exception:

        save_stats()


# ==================================================
# SOUND FUNCTIONS
# ==================================================

def play_beep(
    frequency,
    duration
):

    if (
        sound_enabled
        and SOUND_AVAILABLE
    ):

        try:

            winsound.Beep(
                frequency,
                duration
            )

        except RuntimeError:

            pass


def play_x_sound():

    play_beep(
        600,
        100
    )


def play_o_sound():

    play_beep(
        800,
        100
    )


def play_win_sound():

    play_beep(
        700,
        100
    )

    play_beep(
        900,
        100
    )

    play_beep(
        1100,
        200
    )


def play_draw_sound():

    play_beep(
        400,
        150
    )

    play_beep(
        300,
        200
    )


# ==================================================
# CHECK WINNER
# ==================================================

def check_board_winner(
    test_board
):

    combinations = [

        # Rows

        [(0, 0), (0, 1), (0, 2)],

        [(1, 0), (1, 1), (1, 2)],

        [(2, 0), (2, 1), (2, 2)],


        # Columns

        [(0, 0), (1, 0), (2, 0)],

        [(0, 1), (1, 1), (2, 1)],

        [(0, 2), (1, 2), (2, 2)],


        # Diagonals

        [(0, 0), (1, 1), (2, 2)],

        [(0, 2), (1, 1), (2, 0)]

    ]


    for combination in combinations:

        row1, column1 = combination[0]

        row2, column2 = combination[1]

        row3, column3 = combination[2]


        symbol = test_board[row1][column1]


        if (
            symbol != ""
            and symbol == test_board[row2][column2]
            and symbol == test_board[row3][column3]
        ):

            return symbol


    return None


# ==================================================
# GET WINNING POSITIONS
# ==================================================

def get_winning_positions():

    combinations = [

        [(0, 0), (0, 1), (0, 2)],

        [(1, 0), (1, 1), (1, 2)],

        [(2, 0), (2, 1), (2, 2)],


        [(0, 0), (1, 0), (2, 0)],

        [(0, 1), (1, 1), (2, 1)],

        [(0, 2), (1, 2), (2, 2)],


        [(0, 0), (1, 1), (2, 2)],

        [(0, 2), (1, 1), (2, 0)]

    ]


    for combination in combinations:

        row1, column1 = combination[0]

        row2, column2 = combination[1]

        row3, column3 = combination[2]


        symbol = board[row1][column1]


        if (
            symbol != ""
            and symbol == board[row2][column2]
            and symbol == board[row3][column3]
        ):

            return combination


    return None


# ==================================================
# CHECK DRAW
# ==================================================

def check_draw():

    for row in board:

        for box in row:

            if box == "":

                return False


    return True


# ==================================================
# GET EMPTY BOXES
# ==================================================

def get_empty_boxes():

    empty_boxes = []


    for row in range(3):

        for column in range(3):

            if board[row][column] == "":

                empty_boxes.append(
                    (
                        row,
                        column
                    )
                )


    return empty_boxes


# ==================================================
# EASY AI
# ==================================================

def easy_move():

    empty_boxes = get_empty_boxes()


    if empty_boxes:

        return random.choice(
            empty_boxes
        )


    return None


# ==================================================
# HARD AI
# ==================================================

def hard_move():

    empty_boxes = get_empty_boxes()


    # Try to win

    for row, column in empty_boxes:

        board[row][column] = computer_player


        if (
            check_board_winner(
                board
            )
            == computer_player
        ):

            board[row][column] = ""

            return (
                row,
                column
            )


        board[row][column] = ""


    # Block human

    for row, column in empty_boxes:

        board[row][column] = human_player


        if (
            check_board_winner(
                board
            )
            == human_player
        ):

            board[row][column] = ""

            return (
                row,
                column
            )


        board[row][column] = ""


    # Take center

    if board[1][1] == "":

        return (
            1,
            1
        )


    # Take corners

    corners = [

        (0, 0),

        (0, 2),

        (2, 0),

        (2, 2)

    ]


    available_corners = []


    for row, column in corners:

        if board[row][column] == "":

            available_corners.append(
                (
                    row,
                    column
                )
            )


    if available_corners:

        return random.choice(
            available_corners
        )


    # Random move

    return easy_move()


# ==================================================
# MINIMAX AI
# ==================================================

def minimax(
    test_board,
    maximizing
):

    winner = check_board_winner(
        test_board
    )


    if winner == computer_player:

        return 10


    if winner == human_player:

        return -10


    draw = True


    for row in test_board:

        for box in row:

            if box == "":

                draw = False


    if draw:

        return 0


    if maximizing:

        best_score = -1000


        for row in range(3):

            for column in range(3):

                if (
                    test_board[row][column]
                    == ""
                ):

                    test_board[row][column] = computer_player


                    score = minimax(
                        test_board,
                        False
                    )


                    test_board[row][column] = ""


                    best_score = max(
                        score,
                        best_score
                    )


        return best_score


    else:

        best_score = 1000


        for row in range(3):

            for column in range(3):

                if (
                    test_board[row][column]
                    == ""
                ):

                    test_board[row][column] = human_player


                    score = minimax(
                        test_board,
                        True
                    )


                    test_board[row][column] = ""


                    best_score = min(
                        score,
                        best_score
                    )


        return best_score


# ==================================================
# GET BEST MOVE
# ==================================================

def get_best_move():

    best_score = -1000

    best_move = None


    for row in range(3):

        for column in range(3):

            if board[row][column] == "":

                board[row][column] = computer_player


                score = minimax(
                    board,
                    False
                )


                board[row][column] = ""


                if score > best_score:

                    best_score = score

                    best_move = (
                        row,
                        column
                    )


    return best_move


# ==================================================
# UPDATE SCORE
# ==================================================

def update_score():

    score_label.config(
        text=(
            f"X: {x_score}     "
            f"O: {o_score}     "
            f"Draw: {draw_score}"
        )
    )


# ==================================================
# UPDATE GAME INFO
# ==================================================

def update_game_info():

    if game_mode == "player":

        game_info_label.config(
            text="👥 Player vs Player"
        )


    elif game_mode == "bot":

        game_info_label.config(
            text=(
                f"🤖 Player vs Bot | "
                f"{difficulty}\n"
                f"You: {human_player} | "
                f"Bot: {computer_player}"
            )
        )


# ==================================================
# UPDATE TURN STATUS
# ==================================================

def update_turn_status():

    if game_mode == "bot":

        if current_player == human_player:

            status_label.config(
                text=(
                    f"Your Turn ({human_player})"
                )
            )

        else:

            status_label.config(
                text="Bot is thinking..."
            )


    else:

        status_label.config(
            text=(
                f"{current_player}'s Turn"
            )
        )


# ==================================================
# STOP TIMER
# ==================================================

def stop_timer():

    global timer_id


    if timer_id is not None:

        try:

            window.after_cancel(
                timer_id
            )

        except:

            pass


    timer_id = None


# ==================================================
# UPDATE TIMER
# ==================================================

def update_timer():

    global time_left
    global timer_id


    if not game_running:

        return


    if not timer_enabled:

        timer_label.config(
            text="Timer: OFF"
        )

        return


    # Don't run timer for bot

    if (
        game_mode == "bot"
        and current_player == computer_player
    ):

        timer_label.config(
            text="Bot is thinking..."
        )

        return


    timer_label.config(
        text=f"Time: {time_left}"
    )


    if time_left <= 0:

        timer_id = None

        time_out()

        return


    time_left -= 1


    timer_id = window.after(
        1000,
        update_timer
    )


# ==================================================
# START TURN TIMER
# ==================================================

def start_turn_timer():

    global time_left


    stop_timer()


    if not timer_enabled:

        timer_label.config(
            text="Timer: OFF"
        )

        return


    if (
        game_mode == "bot"
        and current_player == computer_player
    ):

        timer_label.config(
            text="Bot is thinking..."
        )

        return


    time_left = time_limit


    update_timer()


# ==================================================
# TIME OUT
# ==================================================

def time_out():

    global current_player


    if not game_running:

        return


    status_label.config(
        text=(
            f"{current_player} ran out of time!"
        )
    )


    # Change player

    if current_player == "X":

        current_player = "O"

    else:

        current_player = "X"


    update_turn_status()


    start_turn_timer()


    # Bot move

    if (
        game_mode == "bot"
        and current_player == computer_player
    ):

        window.after(
            600,
            computer_move
        )


# ==================================================
# WINNING ANIMATION
# ==================================================

def flash_winner(
    count=0
):

    positions = get_winning_positions()


    if not positions:

        return


    if count >= 6:

        for row, column in positions:

            buttons[row][column].config(
                bg="yellow"
            )


        return


    if count % 2 == 0:

        color = "yellow"

    else:

        color = themes[
            current_theme
        ][
            "board_button"
        ]


    for row, column in positions:

        buttons[row][column].config(
            bg=color
        )


    window.after(
        250,
        lambda: flash_winner(
            count + 1
        )
    )


# ==================================================
# CLEAR BOARD
# ==================================================

def clear_board():

    global board


    board = [

        ["", "", ""],

        ["", "", ""],

        ["", "", ""]

    ]


    board_color = themes[
        current_theme
    ][
        "board_button"
    ]


    for row in range(3):

        for column in range(3):

            buttons[row][column].config(

                text="",

                bg=board_color,

                state="normal"

            )


# ==================================================
# MAKE MOVE
# ==================================================

def make_move(
    row,
    column
):

    global current_player
    global game_running
    global x_score
    global o_score
    global draw_score


    if not game_running:

        return


    if board[row][column] != "":

        return


    # Stop old timer

    stop_timer()


    # Place symbol

    board[row][column] = current_player


    if current_player == "X":

        buttons[row][column].config(

            text="X",

            fg="red"
        )


        play_x_sound()


    else:

        buttons[row][column].config(

            text="O",

            fg="blue"
        )


        play_o_sound()


    # Check winner

    winner = check_board_winner(
        board
    )


    if winner:

        game_running = False


        stats[
            "games_played"
        ] += 1


        if winner == "X":

            x_score += 1

            stats[
                "x_wins"
            ] += 1


        else:

            o_score += 1

            stats[
                "o_wins"
            ] += 1


        # Bot statistics

        if game_mode == "bot":

            if winner == human_player:

                stats[
                    "human_wins"
                ] += 1


            else:

                stats[
                    "bot_wins"
                ] += 1


        save_stats()


        update_score()


        status_label.config(
            text=f"{winner} Wins!"
        )


        play_win_sound()


        flash_winner()


        # Next round

        window.after(
            2500,
            new_round
        )


        return


    # Check draw

    if check_draw():

        game_running = False


        stats[
            "games_played"
        ] += 1


        stats[
            "draws"
        ] += 1


        draw_score += 1


        save_stats()


        update_score()


        status_label.config(
            text="Draw!"
        )


        play_draw_sound()


        window.after(
            2000,
            new_round
        )


        return


    # Change player

    if current_player == "X":

        current_player = "O"

    else:

        current_player = "X"


    update_turn_status()


    # Bot's turn

    if (
        game_mode == "bot"
        and current_player == computer_player
    ):

        timer_label.config(
            text="Bot is thinking..."
        )


        window.after(
            500,
            computer_move
        )


    else:

        start_turn_timer()


# ==================================================
# BUTTON CLICKED
# ==================================================

def button_clicked(
    row,
    column
):

    if not game_running:

        return


    # Human cannot move for bot

    if (
        game_mode == "bot"
        and current_player == computer_player
    ):

        return


    make_move(
        row,
        column
    )


# ==================================================
# COMPUTER MOVE
# ==================================================

def computer_move():

    if not game_running:

        return


    if current_player != computer_player:

        return


    move = None


    if difficulty == "Easy":

        move = easy_move()


    elif difficulty == "Hard":

        move = hard_move()


    elif difficulty == "Impossible":

        move = get_best_move()


    if move:

        row, column = move


        make_move(
            row,
            column
        )


# ==================================================
# NEW ROUND
# ==================================================

def new_round():

    global current_player
    global starting_player
    global game_running


    clear_board()


    # Alternate starter

    if starting_player == "X":

        starting_player = "O"

    else:

        starting_player = "X"


    current_player = starting_player


    game_running = True


    update_game_info()

    update_turn_status()


    # Bot starts

    if (
        game_mode == "bot"
        and current_player == computer_player
    ):

        timer_label.config(
            text="Bot is thinking..."
        )


        window.after(
            500,
            computer_move
        )


    else:

        start_turn_timer()


# ==================================================
# START PLAYER VS PLAYER
# ==================================================

def start_player_game():

    global game_mode
    global current_player
    global starting_player
    global game_running


    game_mode = "player"


    starting_player = "X"

    current_player = starting_player


    game_running = True


    mode_frame.pack_forget()


    game_frame.pack(
        pady=5
    )


    clear_board()


    update_game_info()

    update_turn_status()

    update_score()

    start_turn_timer()


# ==================================================
# SHOW DIFFICULTY MENU
# ==================================================

def show_difficulty_menu():

    mode_frame.pack_forget()


    difficulty_frame.pack(
        pady=40
    )


# ==================================================
# START BOT GAME
# ==================================================

def start_bot_game(
    selected_difficulty
):

    global difficulty


    difficulty = selected_difficulty


    difficulty_frame.pack_forget()


    symbol_frame.pack(
        pady=40
    )


# ==================================================
# CHOOSE SYMBOL
# ==================================================

def choose_symbol(
    symbol
):

    global game_mode
    global human_player
    global computer_player
    global current_player
    global starting_player
    global game_running


    game_mode = "bot"


    human_player = symbol


    if human_player == "X":

        computer_player = "O"

    else:

        computer_player = "X"


    # X always starts first round

    starting_player = "X"

    current_player = starting_player


    game_running = True


    symbol_frame.pack_forget()


    clear_board()


    game_frame.pack(
        pady=5
    )


    update_game_info()

    update_score()

    update_turn_status()


    # Bot starts

    if current_player == computer_player:

        timer_label.config(
            text="Bot is thinking..."
        )


        window.after(
            500,
            computer_move
        )


    else:

        start_turn_timer()


# ==================================================
# SHOW GAME MODE MENU
# ==================================================

def start_game():

    start_button.pack_forget()

    statistics_button.pack_forget()

    settings_button.pack_forget()


    mode_frame.pack(
        pady=50
    )


# ==================================================
# MAIN MENU
# ==================================================

def main_menu():

    global game_running


    game_running = False


    stop_timer()


    game_frame.pack_forget()

    mode_frame.pack_forget()

    difficulty_frame.pack_forget()

    symbol_frame.pack_forget()

    statistics_frame.pack_forget()

    settings_frame.pack_forget()


    start_button.pack(
        pady=20
    )


    statistics_button.pack(
        pady=5
    )


    settings_button.pack(
        pady=5
    )


# ==================================================
# QUIT GAME
# ==================================================

def quit_game():

    global game_running


    game_running = False


    stop_timer()


    main_menu()


# ==================================================
# HUMAN WIN RATE
# ==================================================

def get_human_win_rate():

    bot_games = (

        stats["human_wins"]

        + stats["bot_wins"]

    )


    if bot_games == 0:

        return 0


    return round(

        stats["human_wins"]

        / bot_games

        * 100,

        1

    )


# ==================================================
# SHOW STATISTICS
# ==================================================

def show_statistics():

    start_button.pack_forget()

    statistics_button.pack_forget()

    settings_button.pack_forget()


    statistics_text = f"""

Games Played: {stats["games_played"]}

X Wins: {stats["x_wins"]}

O Wins: {stats["o_wins"]}

Draws: {stats["draws"]}

Human Wins: {stats["human_wins"]}

Bot Wins: {stats["bot_wins"]}

Human Win Rate: {get_human_win_rate()}%

"""


    statistics_label.config(
        text=statistics_text
    )


    statistics_frame.pack(
        pady=30
    )


# ==================================================
# CLOSE STATISTICS
# ==================================================

def close_statistics():

    statistics_frame.pack_forget()


    start_button.pack(
        pady=20
    )


    statistics_button.pack(
        pady=5
    )


    settings_button.pack(
        pady=5
    )


# ==================================================
# TOGGLE SOUND
# ==================================================

def toggle_sound():

    global sound_enabled


    sound_enabled = not sound_enabled


    if sound_enabled:

        sound_button.config(
            text="Sound: ON"
        )


    else:

        sound_button.config(
            text="Sound: OFF"
        )


# ==================================================
# CHANGE THEME
# ==================================================

def change_theme(
    theme_name
):

    global current_theme


    current_theme = theme_name


    apply_theme()


# ==================================================
# SET TIMER
# ==================================================

def set_timer(
    seconds
):

    global timer_enabled
    global time_limit
    global time_left


    stop_timer()


    if seconds == 0:

        timer_enabled = False


        timer_label.config(
            text="Timer: OFF"
        )


    else:

        timer_enabled = True

        time_limit = seconds

        time_left = seconds


        timer_label.config(
            text=f"Time: {seconds}"
        )


# ==================================================
# SHOW SETTINGS
# ==================================================

def show_settings():

    start_button.pack_forget()

    statistics_button.pack_forget()

    settings_button.pack_forget()


    settings_frame.pack(
        pady=20
    )


# ==================================================
# CLOSE SETTINGS
# ==================================================

def close_settings():

    settings_frame.pack_forget()


    start_button.pack(
        pady=20
    )


    statistics_button.pack(
        pady=5
    )


    settings_button.pack(
        pady=5
    )


# ==================================================
# APPLY THEME
# ==================================================

def apply_theme():

    theme = themes[
        current_theme
    ]


    bg_color = theme[
        "background"
    ]


    button_color = theme[
        "button"
    ]


    text_color = theme[
        "text"
    ]


    board_color = theme[
        "board_button"
    ]


    window.config(
        bg=bg_color
    )


    # Frames

    frames = [

        game_frame,

        mode_frame,

        difficulty_frame,

        symbol_frame,

        statistics_frame,

        settings_frame

    ]


    for frame in frames:

        frame.config(
            bg=bg_color
        )


    # Labels

    labels = [

        title_label,

        game_info_label,

        score_label,

        status_label,

        timer_label,

        mode_title,

        difficulty_title,

        symbol_label,

        statistics_title,

        statistics_label,

        settings_title,

        timer_settings_label

    ]


    for label in labels:

        label.config(

            bg=bg_color,

            fg=text_color

        )


    # Board buttons

    for row in buttons:

        for button in row:

            if button.cget("bg") != "yellow":

                button.config(
                    bg=board_color
                )


    # Other buttons

    all_buttons = [

        start_button,

        statistics_button,

        settings_button,

        player_button,

        bot_button,

        easy_button,

        hard_button,

        impossible_button,

        x_symbol_button,

        o_symbol_button,

        quit_button,

        menu_button,

        sound_button,

        light_theme_button,

        dark_theme_button,

        neon_theme_button,

        no_timer_button,

        timer_10_button,

        timer_20_button,

        timer_30_button,

        statistics_back_button,

        settings_back_button

    ]


    for button in all_buttons:

        button.config(

            bg=button_color,

            fg=text_color

        )


# ==================================================
# GAME FRAME
# ==================================================

game_frame = tk.Frame(
    window,
    bg="light blue"
)


# ==================================================
# TITLE
# ==================================================

title_label = tk.Label(

    game_frame,

    text="TIC TAC TOE",

    font=("Arial", 22, "bold"),

    bg="light blue"

)

title_label.grid(

    row=0,

    column=0,

    pady=10,

    padx=5

)


# ==================================================
# MENU BUTTON
# ==================================================

menu_button = tk.Button(

    game_frame,

    text="Menu",

    font=("Arial", 11, "bold"),

    command=main_menu

)

menu_button.grid(

    row=0,

    column=1,

    padx=3

)


# ==================================================
# QUIT BUTTON
# ==================================================

quit_button = tk.Button(

    game_frame,

    text="Quit",

    font=("Arial", 11, "bold"),

    command=quit_game

)

quit_button.grid(

    row=0,

    column=2,

    padx=3

)


# ==================================================
# GAME INFO
# ==================================================

game_info_label = tk.Label(

    game_frame,

    text="",

    font=("Arial", 11, "bold"),

    bg="light blue",

    justify="center"

)

game_info_label.grid(

    row=1,

    column=0,

    columnspan=3,

    pady=5

)


# ==================================================
# SCORE
# ==================================================

score_label = tk.Label(

    game_frame,

    text="X: 0     O: 0     Draw: 0",

    font=("Arial", 14, "bold"),

    bg="light blue"

)

score_label.grid(

    row=2,

    column=0,

    columnspan=3,

    pady=5

)


# ==================================================
# GAME BUTTONS
# ==================================================

for row in range(3):

    button_row = []


    for column in range(3):

        button = tk.Button(

            game_frame,

            text="",

            font=("Arial", 30, "bold"),

            width=4,

            height=2,

            command=lambda r=row, c=column:
                button_clicked(
                    r,
                    c
                )

        )


        button.grid(

            row=row + 3,

            column=column,

            padx=3,

            pady=3

        )


        button_row.append(
            button
        )


    buttons.append(
        button_row
    )


# ==================================================
# STATUS
# ==================================================

status_label = tk.Label(

    game_frame,

    text="",

    font=("Arial", 15, "bold"),

    bg="light blue"

)

status_label.grid(

    row=6,

    column=0,

    columnspan=3,

    pady=8

)


# ==================================================
# TIMER LABEL
# ==================================================

timer_label = tk.Label(

    game_frame,

    text="Time: 10",

    font=("Arial", 13, "bold"),

    bg="light blue"

)

timer_label.grid(

    row=7,

    column=0,

    columnspan=3,

    pady=3

)


# ==================================================
# MODE FRAME
# ==================================================

mode_frame = tk.Frame(
    window,
    bg="light blue"
)


mode_title = tk.Label(

    mode_frame,

    text="Choose Game Mode",

    font=("Arial", 22, "bold"),

    bg="light blue"

)

mode_title.pack(
    pady=20
)


player_button = tk.Button(

    mode_frame,

    text="Player vs Player",

    font=("Arial", 16, "bold"),

    width=20,

    command=start_player_game

)

player_button.pack(
    pady=10
)


bot_button = tk.Button(

    mode_frame,

    text="Player vs Bot",

    font=("Arial", 16, "bold"),

    width=20,

    command=show_difficulty_menu

)

bot_button.pack(
    pady=10
)


# ==================================================
# DIFFICULTY FRAME
# ==================================================

difficulty_frame = tk.Frame(
    window,
    bg="light blue"
)


difficulty_title = tk.Label(

    difficulty_frame,

    text="Choose Difficulty",

    font=("Arial", 22, "bold"),

    bg="light blue"

)

difficulty_title.pack(
    pady=20
)


easy_button = tk.Button(

    difficulty_frame,

    text="Easy",

    font=("Arial", 16, "bold"),

    width=18,

    command=lambda:
        start_bot_game(
            "Easy"
        )

)

easy_button.pack(
    pady=5
)


hard_button = tk.Button(

    difficulty_frame,

    text="Hard",

    font=("Arial", 16, "bold"),

    width=18,

    command=lambda:
        start_bot_game(
            "Hard"
        )

)

hard_button.pack(
    pady=5
)


impossible_button = tk.Button(

    difficulty_frame,

    text="Impossible",

    font=("Arial", 16, "bold"),

    width=18,

    command=lambda:
        start_bot_game(
            "Impossible"
        )

)

impossible_button.pack(
    pady=5
)


# ==================================================
# SYMBOL FRAME
# ==================================================

symbol_frame = tk.Frame(
    window,
    bg="light blue"
)


symbol_label = tk.Label(

    symbol_frame,

    text="Choose Your Symbol",

    font=("Arial", 22, "bold"),

    bg="light blue"

)

symbol_label.pack(
    pady=20
)


x_symbol_button = tk.Button(

    symbol_frame,

    text="Play as X",

    font=("Arial", 16, "bold"),

    width=15,

    command=lambda:
        choose_symbol(
            "X"
        )

)

x_symbol_button.pack(
    pady=10
)


o_symbol_button = tk.Button(

    symbol_frame,

    text="Play as O",

    font=("Arial", 16, "bold"),

    width=15,

    command=lambda:
        choose_symbol(
            "O"
        )

)

o_symbol_button.pack(
    pady=10
)


# ==================================================
# STATISTICS FRAME
# ==================================================

statistics_frame = tk.Frame(
    window,
    bg="light blue"
)


statistics_title = tk.Label(

    statistics_frame,

    text="STATISTICS",

    font=("Arial", 24, "bold"),

    bg="light blue"

)

statistics_title.pack(
    pady=10
)


statistics_label = tk.Label(

    statistics_frame,

    text="",

    font=("Arial", 15),

    bg="light blue",

    justify="left"

)

statistics_label.pack(
    pady=10
)


statistics_back_button = tk.Button(

    statistics_frame,

    text="Back",

    font=("Arial", 14, "bold"),

    width=15,

    command=close_statistics

)

statistics_back_button.pack(
    pady=20
)


# ==================================================
# SETTINGS FRAME
# ==================================================

settings_frame = tk.Frame(
    window,
    bg="light blue"
)


settings_title = tk.Label(

    settings_frame,

    text="SETTINGS",

    font=("Arial", 24, "bold"),

    bg="light blue"

)

settings_title.pack(
    pady=10
)


# Sound

sound_button = tk.Button(

    settings_frame,

    text="Sound: ON",

    font=("Arial", 14, "bold"),

    width=20,

    command=toggle_sound

)

sound_button.pack(
    pady=5
)


# Theme buttons

light_theme_button = tk.Button(

    settings_frame,

    text="Light Theme",

    font=("Arial", 14, "bold"),

    width=20,

    command=lambda:
        change_theme(
            "Light"
        )

)

light_theme_button.pack(
    pady=3
)


dark_theme_button = tk.Button(

    settings_frame,

    text="Dark Theme",

    font=("Arial", 14, "bold"),

    width=20,

    command=lambda:
        change_theme(
            "Dark"
        )

)

dark_theme_button.pack(
    pady=3
)


neon_theme_button = tk.Button(

    settings_frame,

    text="Neon Theme",

    font=("Arial", 14, "bold"),

    width=20,

    command=lambda:
        change_theme(
            "Neon"
        )

)

neon_theme_button.pack(
    pady=3
)


# Timer settings title

timer_settings_label = tk.Label(

    settings_frame,

    text="TURN TIMER",

    font=("Arial", 16, "bold"),

    bg="light blue"

)

timer_settings_label.pack(
    pady=(15, 5)
)


# No timer

no_timer_button = tk.Button(

    settings_frame,

    text="No Timer",

    font=("Arial", 13, "bold"),

    width=20,

    command=lambda:
        set_timer(
            0
        )

)

no_timer_button.pack(
    pady=2
)


# 10 seconds

timer_10_button = tk.Button(

    settings_frame,

    text="10 Seconds",

    font=("Arial", 13, "bold"),

    width=20,

    command=lambda:
        set_timer(
            10
        )

)

timer_10_button.pack(
    pady=2
)


# 20 seconds

timer_20_button = tk.Button(

    settings_frame,

    text="20 Seconds",

    font=("Arial", 13, "bold"),

    width=20,

    command=lambda:
        set_timer(
            20
        )

)

timer_20_button.pack(
    pady=2
)


# 30 seconds

timer_30_button = tk.Button(

    settings_frame,

    text="30 Seconds",

    font=("Arial", 13, "bold"),

    width=20,

    command=lambda:
        set_timer(
            30
        )

)

timer_30_button.pack(
    pady=2
)


# Back button

settings_back_button = tk.Button(

    settings_frame,

    text="Back",

    font=("Arial", 14, "bold"),

    width=20,

    command=close_settings

)

settings_back_button.pack(
    pady=15
)


# ==================================================
# MAIN MENU BUTTONS
# ==================================================

start_button = tk.Button(

    window,

    text="START GAME",

    font=("Arial", 18, "bold"),

    width=20,

    command=start_game

)


statistics_button = tk.Button(

    window,

    text="STATISTICS",

    font=("Arial", 15, "bold"),

    width=20,

    command=show_statistics

)


settings_button = tk.Button(

    window,

    text="SETTINGS",

    font=("Arial", 15, "bold"),

    width=20,

    command=show_settings

)


# ==================================================
# START PROGRAM
# ==================================================

load_stats()


apply_theme()


start_button.pack(
    pady=30
)


statistics_button.pack(
    pady=5
)


settings_button.pack(
    pady=5
)


window.mainloop()


