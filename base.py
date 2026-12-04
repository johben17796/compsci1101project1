"""
CSCI1101 Quiz Project
By Ben, Garrett, and Ollie
We're going to do a Jeopardy style quiz, where you answer questions from categories you've selected to earn a total of $4500
sources used for learning: 
https://docs.python.org/3/tutorial/datastructures.html
https://docs.python.org/3/library/stdtypes.html
https://docs.python.org/3/tutorial/controlflow.html
https://www.freecodecamp.org/news/sort-dictionary-by-value-in-python/
https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
"""

from random import randint
from display_box import DisplayBox
from typing import TextIO

#Each entry in the dictionaries corresponds to a dollar amount key with a tuple value for both the question and the answer. 
categories: dict[str, dict[str, tuple[str, str]]] = {
    "wonders": {
        "100": ("The ancient wonder in Egypt:\n", "pyramid"),
        "200": ("The place the hanging gardens were:\n", "babylon"),
        "300": ("It spans 13,000 miles:\n", "wall"),
        "400": ("He's the 8th wonder of the world:\n", "andre"),
        "500": ("The wondrous statue of this god was erected by Phidias:\n", "zeus")},
    "food": {
        "100": ("A common fried potato product is named for this country:\n", "france"),
        "200": ("The Elvis sandwich usually contains peanut butter and this:\n", "banana"),
        "300": ("Hummus is primarily made from this legume, contrary to its name, it does not contain any poultry:\n", "chickpea"),
        "400": ("This cheese is made backwards:\n", "edam"),
        "500": ("A tangelo is a cross between a tangerine and this ancestor of the grapefruit:\n", "pomelo")},
    "books": {
        "100": ("With total sales reaching over 5 billion, this book has the most purchases of all time:\n", "bible"),
        "200": ("He asks us to call him \"Ishmael\", but this is what his name actually is:\n", "ahab"),
        "300": ("This graphic novel talks of a Greek army facing insurmountable odds:\n", "300"),
        "400": ("This Dickens novel revolves around an orphan named Pip:\n", "great expectations"),
        "500": ("His book about the things that make people successful is read in many a high school English class:\n", "gladwell")},
    "pop culture": {
        "100": ("This Vikings quarterback suffered a concussion in week 1 of the 2026 season:\n", "murray"),
        "200": ("Named for a comic, this Spider-Man movie released July of 2026:\n", "brand new day"),
        "300": ("This legendary country musician with her own theme park passed away in August of 2026:\n", "parton"),
        "400": ("A former Timberwolf, he won the 2026 NBA championship with the New York Knicks. \nand then got married in the summer!:\n", "towns"),
        "500": ("Unironically Dave Strider's creator:\n", "hussie")},
    "music": {
        "100": ("Not the son of a king, but this musician: \n", "prince"),
        "200": ("Band named for a horror movie that was released in 1963:\n", "black sabbath"),
        "300": ("Both Joan Jett and Thin Lizzy have a bad \"this\",\n Taylor Swift had an era named after it\n", "reputation"),
        "400": ('"Never forget." Not this tragic day, but this other important September date:\n', "21"),
        "500": ("This band released the song Seven Wonders in 1987.\n They likely had more than seven break-ups:\n", "fleetwood mac")}
    }

class JeopardyGame:

    def __init__(self, questions: dict[str, dict[str, tuple[str, str]]]) -> None:
        self.money = 0
        self.questions = questions
        self.daily_double = questions[list(questions)[randint(0, 4)]][str(randint(1, 5) * 100)]
        self.first_time: bool = True

    #this runs the game until someone runs out of questions or earns a total of $4500
    # def main() -> None:
    def end_game(self, final_money: int) -> None:
        """
        Called to end the game and handle leaderboards.

        Parameters
        ----------
        final_money : int
            the money that the player has, determines whether or not they get to post to the leaderboard.
        """
        try:
            leaderboard_file: TextIO = open("jeopardy_leaderboard.txt", "r+", encoding="UTF-8")
        except IOError:
            print("No leaderboard already exists, creating default...")
            leaderboard_file: TextIO = open("jeopardy_leaderboard.txt", "w+", encoding="UTF-8")
            leaderboard_file.writelines(["Garrett | $3700\n", "Ollie | $2500\n", "Ben | $2100\n"])
            leaderboard_file.seek(0)
        finally:
            lines: list[str] = leaderboard_file.readlines()
            line: str
            score: dict[str, int] = {}
            for line in lines:
                scores = line.split(" | ") # pipe as separator because that is consistent with the way the categories and values are laid out
                # print(scores)
                score[scores[0]] = int(scores[1].strip(" $"))
            if final_money >= 2000: #placeholder amount, replace with our actually desired threshold.
                submitted_username = input("Congratulations, you have earned enough money to be placed on the leaderboard!\nPlease enter your name: ")
                score[submitted_username] = int(self.money)
            sorted_scores = dict(sorted(score.items(), key=lambda x:x[1], reverse=True)) # cited from last link in the multi line comment at the top
            # print(sorted_scores)
            name2: str
            score2: int
            leaderboard_file.close() # Close and reopen fixes a lot of errors we had before.
            leaderboard_file: TextIO = open("jeopardy_leaderboard.txt", "w", encoding="UTF-8")
            # leaderboard_file.truncate(0)
            first_place: bool = True # to be used to make the first place score function differently
            for name2, score2 in sorted_scores.items():
                    if first_place:
                        print(DisplayBox("HIGH SCORE").add_text(f"{name2} | ${score2}"))
                        first_place = False
                    else:   
                        print(DisplayBox(f"{name2} | ${score2}"))
                    leaderboard_file.write(f"{name2} | ${score2}\n")
            #TODO: make this a function
            leaderboard_file.close()

    def ask_dollar_amount(self, category: dict[str, tuple[str, str]]) -> str:
        """
        Called to ask for a dollar amount from the player and handle the input

        Parameters
        ----------
        category : dict[str, tuple[str, str]]
            The category which the user previously asked for.
        
        Returns
        -------
        str
            The output is the selected dollar reward as a string. 
            Gets fed into the ask_question function.
        """
        print(DisplayBox("Now, please choose a $ amount. Your options are:")
        .add_separator()
        .add_list(list(category)))
        # Prompt user for the dollar amount, looping back if it is unavailable
        output: str = ""
        while True:
            output = input("> ")
            if output in category:
                break
            print(DisplayBox("Please choose a number shown above"))
        return output

    def prompt_double_wager(self, user_money: int) -> str:
        """
        Asks the contestant for a wager, up to either their current amount
        of money, or 1000 dollars if they have less 

        Parameters
        ----------
        user_money : int
            The amount of money the user has already earned.

        Returns
        -------
        str
            returns a string to be used in the ask_question function as the new
            dollars, as opposed to the questions original value.
        """

        user_money = min(user_money, 1000)
        print(f"How much would you like to wager?\nYou can wager up to ${user_money}")
        while True:
            try:
                wager: str = input()
                if not (0 < int(wager) <= user_money):
                    raise IndexError
                break
            except IndexError:
                print(f"You cannot bet that much! Try again.\nYou can wager up to ${user_money}")
            except ValueError:
                print(f"That is not a number, Try again.\nYou can wager up to ${user_money}")
        return wager
    
    def ask_question(self, category: dict[str, tuple[str, str]]) -> int:
        """
        Asks the user the question, removing the entry from the category dictionary in the process.
        If the question asked is the daily double, the user is redirected to ``base.double_wager``

        Returns
        -------
        int
            The reward the player received for answering the question. Can be negative.
        """
        dollars: str = self.ask_dollar_amount(category)
        question: tuple[str, str] = category.pop(dollars)
        if (question == self.daily_double):
            print("You've just hit the daily double!")
            dollars = self.prompt_double_wager(self.money)
        reward: int = 0
        answer: str = input(question[0])

        # if the answer is in the string, with any capitalization, add money. other, remove money
        if question[1] in answer.lower():
            reward += int(dollars)
            print(f"Correct! You now have {self.money + reward} dollars.")
        else:
            reward -= int(dollars)
            print(f"Incorrect! You now have {self.money + reward} dollars.")
        return reward

    def welcome_user(self):
        welcome: DisplayBox = DisplayBox()
        if self.first_time:
            welcome.add_text("Welcome to Jeopardy! Collect as much money as possible by")
            welcome.add_text("answering questions correctly! Your categories are:")
            self.first_time = False
        else:
            welcome.add_text("Welcome back to Jeopardy! Your categories are:")
        welcome.add_separator().add_list((category.title() for category in self.questions), spaces=1)
        print(welcome)
    
    def get_remaining_questions(self) -> int:
        total = 0
        for category in self.questions.values():
            total += len(category)
        return total

    def begin_main_loop(self):
        while self.get_remaining_questions() > 0:
            self.welcome_user()
            # Prompt user for the category, looping back if it doesn't match a category
            while True:
                category: str = input("> ").lower()
                if category in self.questions and len(self.questions.get(category)) > 0:
                    break
                print("Please input a valid category as shown above!")
            self.money += self.ask_question(self.questions[category])
            if len(self.questions[category]) == 0:
                self.questions.pop(category)
        if self.money >= 2000:
            print(f"Congratulations! You have reached the end of Jeopardy.\nYou finished with a grand total of {self.money} dollars!")
            #TODO. Allow a player to enter their name.
        else:
            print(f"You lose!\nYou ran out of questions and only made {self.money} dollars.") #NOTE EDIT THIS TO MAKE MORE SENSE!!!
        self.end_game(self.money)


def main() -> None:
    game = JeopardyGame(categories)
    game.begin_main_loop()

if __name__ == "__main__":
    main()
