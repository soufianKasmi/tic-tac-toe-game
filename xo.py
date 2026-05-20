class Player:
    def __init__(self):
        self.name = ""
        self.symbole = ""
    def choose_name(self):
        while True:
            name = input("enter your name (only letters ): ")
            if name.isalpha():
                self.name = name
                break
            print("invalid name (please only letters ): ")
    def choose_symbole(self):
        while True :
            symbole = input(f"{self.name}, choose your symbole (only one letter) : ") 
            if symbole.isalpha() and len(symbole)== 1 :
                self.symbole = symbole.upper()
                break
            print("invalid symbole (ONLY ONE LETTER ) : ")

class Menu:
    def display_main_menu(self):
        print("Welcom to my X-O game! ")
        print("1.start the game ")
        print("2.Quit the game ")
        chioce = input("enter your choice (1 or 2): ")
        return chioce
    def display_endgame_menu(self):
        Menu_text = """
            GAME OVER ! 
            1.Restart the game
        
            2.Quit the game
            enter your choice (1 or 2 ): 
            """
        choice = input(Menu_text)
        return choice

class Board:
    def __init__(self):
        self.board=[str(x) for x in range (1,10)]

    def display_board(self):
        for i in range(0 , 9 , 3):
            print("|".join(self.board[i: i+3]))
            if i<6 :
                print("-"*5)
    def  update_board(self,choice,symbol):
        if self.is_valide_move(choice):
            self.board[choice-1] = symbol
            return True 
        return False
          

    def is_valide_move(self,choice) :
        return self.board[choice-1].isdigit()
    def reset_board(self):
        self.board=[str(x) for x in range (1,10)]

class Game:
    def __init__(self):
        self.players = [Player(), Player()]
        self.board = Board()
        self.menu = Menu()
        self.current_player_index = 0

    def start_game(self):
        choice =  self.menu.display_main_menu()      
        if choice == "1":
            self.setup_players()
            self.play_game()
        else: 
            self.quit_game()
     
    def setup_players(self):
        for number, player in enumerate(self.players, start=1) :
            print(f"player {number}  details :   ")
            player.choose_name()
            player.choose_symbole()
            print("-"*20)

    def play_game(self):       
        while True :
            self.player_turn()
            if self.check_win() ==True or self.check_draw() == True :
                choice = self.menu.display_endgame_menu()
                if choice == "1" :
                    self.restart_game()
                else:
                    self.quit_game()
                    break

    def restart_game(self):
        self.board.reset_board()
        self.current_player_index = 0
        self.play_game()

    def check_win(self):
        win_combaination = [ 
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]   
        for combo in win_combaination :
            if ( self.board.board[combo[0]] == self.board.board[combo[1]]== self.board.board[combo[2]]) :
                return True
        return False
    
    def check_draw(self):
        return all(not cell.isdigit() for cell in self.board.board)

    def player_turn(self):
        player = self.players[self.current_player_index]
        self.board.display_board()
        print(f" {player.name}'s turn ({player.symbole})")
        while True :
            try:
                cell_choice = int(input("enter a cell (1-9) : ") )
                if 1<=cell_choice<=9 and self.board.update_board(cell_choice, player.symbole) :
                    break
                else :
                    print("invalid move .try again. ")
            except ValueError:
                print("please enter a number between 1 and 9 .")
        self.switch_player()   
    def switch_player(self):
        self.current_player_index = 1 - self.current_player_index  

    def quit_game(self):
        print("thank you for playing ")

game1 = Game()
game1.start_game()