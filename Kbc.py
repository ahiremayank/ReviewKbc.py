"""
Kaun Banega Crorepati (KBC) - Indian Game Show Simulator
A game where players answer multiple choice questions to win prize money
Features: Lifelines (50-50, Audience Poll), Safe Amounts, Beautiful UI
"""

import random
from typing import List, Dict, Tuple

class KBCGame:
    """KBC Game Class - Manages the entire game flow"""
    
    # Prize money levels with safe amounts
    PRIZE_MONEY = [
        100,
        500,
        1000,
        5000,
        10000,
        25000,
        50000,
        100000,
        500000,
        1000000,
        10000000  # Crorepati - final prize
    ]
    
    # Safe money levels (guaranteed minimum)
    SAFE_AMOUNTS = [0, 0, 0, 5000, 5000, 5000, 25000, 25000, 100000, 100000, 10000000]
    
    # Questions database
    QUESTIONS = [
        {
            "question": "What is the capital of India?",
            "options": ["Mumbai", "New Delhi", "Bangalore", "Kolkata"],
            "correct": 1
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Jupiter", "Mars", "Saturn"],
            "correct": 2
        },
        {
            "question": "Who is known as the Father of the Nation in India?",
            "options": ["Jawaharlal Nehru", "Mahatma Gandhi", "Sardar Patel", "B.R. Ambedkar"],
            "correct": 1
        },
        {
            "question": "What is the largest ocean in the world?",
            "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
            "correct": 3
        },
        {
            "question": "Which is the longest river in India?",
            "options": ["Brahmaputra", "Ganges", "Godavari", "Yamuna"],
            "correct": 1
        },
        {
            "question": "How many strings does a sitar have?",
            "options": ["4", "6", "7", "5"],
            "correct": 2
        },
        {
            "question": "What is the SI unit of electric current?",
            "options": ["Volt", "Ampere", "Ohm", "Watt"],
            "correct": 1
        },
        {
            "question": "In which year did India gain independence?",
            "options": ["1945", "1947", "1950", "1948"],
            "correct": 1
        },
        {
            "question": "Who painted the Mona Lisa?",
            "options": ["Michelangelo", "Leonardo da Vinci", "Raphael", "Donatello"],
            "correct": 1
        },
        {
            "question": "What is the chemical symbol for Gold?",
            "options": ["Go", "Gd", "Au", "Ag"],
            "correct": 2
        },
        {
            "question": "How many continents are there?",
            "options": ["5", "6", "7", "8"],
            "correct": 2
        }
    ]
    
    def __init__(self):
        """Initialize the game"""
        self.current_level = 0
        self.total_prize = 0
        self.game_over = False
        self.lifelines_used = {"50-50": False, "Audience Poll": False}
        self.questions = self.QUESTIONS.copy()
    
    def print_banner(self, text: str, width: int = 70) -> None:
        """Print a formatted banner"""
        print("=" * width)
        print(text.center(width))
        print("=" * width)
    
    def print_separator(self, width: int = 70) -> None:
        """Print a separator line"""
        print("-" * width)
    
    def display_welcome(self) -> None:
        """Display welcome screen"""
        print("\n")
        self.print_banner("🎬 WELCOME TO KAUN BANEGA CROREPATI 🎬")
        self.print_banner("The Biggest Game Show on Television!")
        print()
        self.display_prize_ladder()
        print()
        print("📋 GAME RULES:")
        print("   • Answer 11 consecutive questions to win the JACKPOT!")
        print("   • Select the correct option (1, 2, 3, or 4)")
        print("   • Type 'quit' to exit and take your winnings")
        print()
        print("🎁 LIFELINES (Use wisely - each lifeline can be used ONCE):")
        print("   • 50-50: Removes 2 wrong answers from the options")
        print("   • Audience Poll: Audience votes to help you choose")
        print()
        print("💰 SAFE AMOUNTS - You won't go below these amounts:")
        safe_info = []
        for i in range(0, len(self.SAFE_AMOUNTS), 3):
            level = i + 1
            amount = self.SAFE_AMOUNTS[i] if i < len(self.SAFE_AMOUNTS) else 0
            if amount > 0:
                safe_info.append(f"Level {level}: ₹ {amount:,}")
        print("   " + " | ".join(safe_info[:3]))
        print()
        self.print_separator()
        input("Press Enter to START the game... 🚀")
    
    def display_prize_ladder(self) -> None:
        """Display prize money ladder"""
        print("💰 PRIZE MONEY LADDER:")
        self.print_separator()
        for i, prize in enumerate(self.PRIZE_MONEY, 1):
            if prize >= 10000000:
                marker = "🏆 JACKPOT! 🏆"
            elif prize >= 1000000:
                marker = "⭐ MEGA"
            else:
                marker = ""
            print(f"   Level {i:2d}: ₹ {prize:>11,}  {marker}")
        self.print_separator()
    
    def use_fifty_fifty(self, correct_answer: int, current_options: List[str]) -> List[int]:
        """50-50 Lifeline: Remove 2 wrong answers"""
        if self.lifelines_used["50-50"]:
            print("   ❌ 50-50 lifeline already used!")
            return []
        
        wrong_indices = [i for i in range(4) if i != correct_answer]
        random.shuffle(wrong_indices)
        removed = wrong_indices[:2]
        
        self.lifelines_used["50-50"] = True
        print()
        print("   🎯 50-50 ACTIVATED!")
        print(f"   ✂️  Removing 2 wrong answers...")
        return sorted(removed, reverse=True)
    
    def use_audience_poll(self, correct_answer: int) -> None:
        """Audience Poll Lifeline: Show audience voting results"""
        if self.lifelines_used["Audience Poll"]:
            print("   ❌ Audience Poll lifeline already used!")
            return
        
        self.lifelines_used["Audience Poll"] = True
        
        # Generate biased random votes (correct answer gets highest percentage)
        votes = [random.randint(5, 25) for _ in range(4)]
        votes[correct_answer] = random.randint(30, 60)
        total_votes = sum(votes)
        
        print()
        print("   📊 AUDIENCE POLL RESULTS:")
        print("   " + "-" * 50)
        for i, vote_count in enumerate(votes, 1):
            percentage = (vote_count / total_votes) * 100
            bar = "█" * int(percentage / 5)
            print(f"   Option {i}: {bar:<10} {percentage:.1f}% ({vote_count} votes)")
        print("   " + "-" * 50)
    
    def display_lifeline_status(self) -> None:
        """Display available lifelines"""
        print()
        print("   🎁 LIFELINES AVAILABLE:")
        status_50_50 = "✅ Available" if not self.lifelines_used["50-50"] else "❌ Used"
        status_poll = "✅ Available" if not self.lifelines_used["Audience Poll"] else "❌ Used"
        print(f"   • 50-50: {status_50_50} (Press '5' to use)")
        print(f"   • Audience Poll: {status_poll} (Press '6' to use)")
    
    def get_question_input(self, question: Dict) -> Tuple[int, bool]:
        """Get user input for a question"""
        while True:
            self.display_lifeline_status()
            print()
            
            try:
                user_input = input("   Your answer (1-4), lifeline (5-6), or 'quit': ").strip().lower()
                
                if user_input == 'quit':
                    return -1, True
                elif user_input == '5':
                    removed = self.use_fifty_fifty(question['correct'], question['options'])
                    if removed:
                        print()
                        print("   Remaining options:")
                        for i, option in enumerate(question['options'], 1):
                            if i - 1 not in removed:
                                print(f"   {i}. {option}")
                    continue
                elif user_input == '6':
                    self.use_audience_poll(question['correct'])
                    continue
                
                answer = int(user_input)
                if answer not in [1, 2, 3, 4]:
                    print("   ❌ Please enter a number between 1 and 4!")
                    continue
                
                return answer - 1, False  # Convert to 0-based index
                
            except ValueError:
                print("   ❌ Invalid input! Please enter 1-4, 5, 6, or 'quit'")
    
    def display_question(self, question_num: int, question: Dict, prize: int) -> None:
        """Display a question"""
        print()
        print("⭐" * 35)
        print(f"Question #{question_num} for ₹ {prize:,}".center(70))
        print("⭐" * 35)
        print()
        print(f"  {question['question']}")
        print()
        for i, option in enumerate(question['options'], 1):
            print(f"  {i}. {option}")
    
    def play_round(self) -> None:
        """Play a single round"""
        if self.current_level >= len(self.questions):
            return
        
        question = self.questions[self.current_level]
        prize = self.PRIZE_MONEY[self.current_level]
        
        self.display_question(self.current_level + 1, question, prize)
        answer, quit_game = self.get_question_input(question)
        
        if quit_game:
            self.game_over = True
            if self.current_level > 0:
                safe_amount = self.SAFE_AMOUNTS[self.current_level - 1]
                self.total_prize = max(prize - self.PRIZE_MONEY[self.current_level], safe_amount)
                self.total_prize = self.PRIZE_MONEY[self.current_level - 1]
            return
        
        print()
        if answer == question['correct']:
            self.total_prize = prize
            print("   ✅ CORRECT ANSWER! 🎉🎉🎉")
            print(f"   You have won: ₹ {self.total_prize:,}")
            self.current_level += 1
            
            if self.current_level < len(self.questions):
                next_prize = self.PRIZE_MONEY[self.current_level]
                print(f"   Next question is for ₹ {next_prize:,}")
            
            input("   Press Enter to continue...")
        else:
            print("   ❌ WRONG ANSWER! 😞")
            print(f"   The correct answer was: {question['options'][question['correct']]}")
            print()
            
            if self.current_level == 0:
                self.total_prize = 0
            else:
                safe_amount = self.SAFE_AMOUNTS[self.current_level - 1]
                self.total_prize = max(self.PRIZE_MONEY[self.current_level - 1], safe_amount)
            
            print(f"   You take away: ₹ {self.total_prize:,}")
            self.game_over = True
    
    def display_game_over(self) -> None:
        """Display game over screen"""
        print()
        self.print_banner("🎬 GAME OVER 🎬", 70)
        print()
        
        if self.current_level == len(self.questions):
            print("   " + "🏆" * 20)
            print("   CONGRATULATIONS! YOU ARE A CROREPATI! 🏆".center(70))
            print("   " + "🏆" * 20)
            print()
            print(f"   You have won the JACKPOT: ₹ {self.PRIZE_MONEY[-1]:,}".center(70))
        else:
            if self.current_level > 0:
                print(f"   You reached Level {self.current_level}".center(70))
            else:
                print("   You couldn't answer the first question.".center(70))
            print(f"   You take away: ₹ {self.total_prize:,}".center(70))
        
        print()
        self.print_separator()
        print()
    
    def play(self) -> None:
        """Main game loop"""
        self.display_welcome()
        
        while self.current_level < len(self.questions) and not self.game_over:
            self.play_round()
        
        self.display_game_over()


def main():
    """Main function - Entry point of the program"""
    try:
        while True:
            game = KBCGame()
            game.play()
            
            print()
            play_again = input("Do you want to play again? (yes/no): ").strip().lower()
            if play_again not in ['yes', 'y']:
                print()
                print("🎬 Thank you for playing KBC! See you next time! 👋".center(70))
                print("=" * 70)
                break
    
    except KeyboardInterrupt:
        print("\n\n👋 Game interrupted. Thanks for playing!")
    except Exception as e:
        print(f"❌ An error occurred: {e}")


if __name__ == "__main__":
    main()

