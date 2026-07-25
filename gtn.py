import tkinter as tk
from tkinter import messagebox, ttk
import random
import time

class GuessTheNumber:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Guess the Number")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#1a1a2e')
        
        # Game variables
        self.secret_number = 0
        self.attempts = 0
        self.max_attempts = 10
        self.difficulty = "Medium"
        self.range_min = 1
        self.range_max = 100
        self.guesses_history = []
        self.game_over = False
        self.start_time = 0
        self.score = 0
        self.high_score = 0
        
        # Load high score
        self.load_high_score()
        
        # Setup UI
        self.setup_ui()
        
        # Start new game
        self.new_game()
        
        # Bind keyboard events
        self.bind_keyboard()
        
    def setup_ui(self):
        # Title Frame
        title_frame = tk.Frame(self.root, bg='#1a1a2e')
        title_frame.pack(pady=15)
        
        title_label = tk.Label(
            title_frame,
            text="🎯 GUESS THE NUMBER",
            font=('Helvetica', 24, 'bold'),
            fg='#e94560',
            bg='#1a1a2e'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Can you guess the secret number?",
            font=('Helvetica', 12),
            fg='#a8a8b3',
            bg='#1a1a2e'
        )
        subtitle_label.pack()
        
        # Score Frame
        score_frame = tk.Frame(self.root, bg='#1a1a2e')
        score_frame.pack(pady=10, fill='x', padx=20)
        
        self.score_label = tk.Label(
            score_frame,
            text="Score: 0",
            font=('Helvetica', 14, 'bold'),
            fg='#4ecca3',
            bg='#1a1a2e'
        )
        self.score_label.pack(side='left')
        
        self.high_score_label = tk.Label(
            score_frame,
            text=f"🏆 High Score: {self.high_score}",
            font=('Helvetica', 14, 'bold'),
            fg='#ffd93d',
            bg='#1a1a2e'
        )
        self.high_score_label.pack(side='right')
        
        # Game Info Frame
        info_frame = tk.Frame(self.root, bg='#16213e', relief='ridge', bd=2)
        info_frame.pack(pady=10, padx=20, fill='x')
        
        self.range_label = tk.Label(
            info_frame,
            text="Range: 1 - 100",
            font=('Helvetica', 14),
            fg='white',
            bg='#16213e'
        )
        self.range_label.pack(pady=5)
        
        self.attempts_label = tk.Label(
            info_frame,
            text=f"Attempts: 0/{self.max_attempts}",
            font=('Helvetica', 14),
            fg='#a8a8b3',
            bg='#16213e'
        )
        self.attempts_label.pack(pady=5)
        
        # Progress Bar
        self.progress = ttk.Progressbar(
            info_frame,
            length=400,
            mode='determinate',
            maximum=self.max_attempts
        )
        self.progress.pack(pady=10, padx=20)
        self.progress['value'] = 0
        
        # Main Display Frame
        display_frame = tk.Frame(self.root, bg='#1a1a2e')
        display_frame.pack(pady=20)
        
        self.message_label = tk.Label(
            display_frame,
            text="Enter your guess below!",
            font=('Helvetica', 16, 'bold'),
            fg='white',
            bg='#1a1a2e'
        )
        self.message_label.pack(pady=10)
        
        # Hint Label
        self.hint_label = tk.Label(
            display_frame,
            text="💡",
            font=('Helvetica', 18),
            fg='#f7d794',
            bg='#1a1a2e'
        )
        self.hint_label.pack(pady=5)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg='#1a1a2e')
        input_frame.pack(pady=15)
        
        # Entry
        self.guess_entry = tk.Entry(
            input_frame,
            font=('Helvetica', 20, 'bold'),
            width=10,
            justify='center',
            bg='#16213e',
            fg='white',
            relief='flat',
            bd=3
        )
        self.guess_entry.pack(side='left', padx=10)
        self.guess_entry.focus()
        
        # Guess Button
        self.guess_button = tk.Button(
            input_frame,
            text="GUESS",
            font=('Helvetica', 16, 'bold'),
            bg='#e94560',
            fg='white',
            padx=25,
            pady=10,
            relief='flat',
            cursor='hand2',
            command=self.make_guess
        )
        self.guess_button.pack(side='left', padx=10)
        
        # Add hover effect to button
        self.guess_button.bind('<Enter>', lambda e: self.guess_button.configure(bg='#c73852'))
        self.guess_button.bind('<Leave>', lambda e: self.guess_button.configure(bg='#e94560'))
        
        # History Frame
        history_frame = tk.Frame(self.root, bg='#1a1a2e')
        history_frame.pack(pady=10, fill='both', expand=True, padx=20)
        
        history_label = tk.Label(
            history_frame,
            text="📋 Your Guesses",
            font=('Helvetica', 14, 'bold'),
            fg='#a8a8b3',
            bg='#1a1a2e'
        )
        history_label.pack()
        
        # History Listbox with Scrollbar
        list_frame = tk.Frame(history_frame, bg='#1a1a2e')
        list_frame.pack(fill='both', expand=True, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame, bg='#1a1a2e')
        scrollbar.pack(side='right', fill='y')
        
        self.history_listbox = tk.Listbox(
            list_frame,
            font=('Helvetica', 12),
            bg='#16213e',
            fg='white',
            selectmode='single',
            height=6,
            yscrollcommand=scrollbar.set,
            relief='flat'
        )
        self.history_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.history_listbox.yview)
        
        # Control Buttons Frame
        control_frame = tk.Frame(self.root, bg='#1a1a2e')
        control_frame.pack(pady=15, padx=20, fill='x')
        
        # New Game Button
        self.new_game_btn = tk.Button(
            control_frame,
            text="🔄 New Game",
            font=('Helvetica', 14, 'bold'),
            bg='#4ecca3',
            fg='#1a1a2e',
            padx=20,
            pady=8,
            relief='flat',
            cursor='hand2',
            command=self.new_game
        )
        self.new_game_btn.pack(side='left', padx=5)
        self.new_game_btn.bind('<Enter>', lambda e: self.new_game_btn.configure(bg='#3db891'))
        self.new_game_btn.bind('<Leave>', lambda e: self.new_game_btn.configure(bg='#4ecca3'))
        
        # Difficulty Dropdown
        difficulty_frame = tk.Frame(control_frame, bg='#1a1a2e')
        difficulty_frame.pack(side='right')
        
        tk.Label(
            difficulty_frame,
            text="Difficulty:",
            font=('Helvetica', 12),
            fg='#a8a8b3',
            bg='#1a1a2e'
        ).pack(side='left', padx=5)
        
        self.difficulty_var = tk.StringVar(value="Medium")
        difficulty_menu = ttk.Combobox(
            difficulty_frame,
            textvariable=self.difficulty_var,
            values=["Easy", "Medium", "Hard", "Expert"],
            state='readonly',
            width=10,
            font=('Helvetica', 12)
        )
        difficulty_menu.pack(side='left', padx=5)
        difficulty_menu.bind('<<ComboboxSelected>>', self.change_difficulty)
        
        # Hint Button
        self.hint_button = tk.Button(
            control_frame,
            text="💡 Hint",
            font=('Helvetica', 12, 'bold'),
            bg='#f7d794',
            fg='#1a1a2e',
            padx=15,
            pady=8,
            relief='flat',
            cursor='hand2',
            command=self.give_hint
        )
        self.hint_button.pack(side='right', padx=5)
        self.hint_button.bind('<Enter>', lambda e: self.hint_button.configure(bg='#f5cd6d'))
        self.hint_button.bind('<Leave>', lambda e: self.hint_button.configure(bg='#f7d794'))
        
    def new_game(self):
        """Start a new game"""
        # Reset game variables
        self.attempts = 0
        self.guesses_history = []
        self.game_over = False
        self.start_time = time.time()
        
        # Set range based on difficulty
        self.set_difficulty_range()
        
        # Generate secret number
        self.secret_number = random.randint(self.range_min, self.range_max)
        
        # Update UI
        self.range_label.config(text=f"Range: {self.range_min} - {self.range_max}")
        self.attempts_label.config(text=f"Attempts: 0/{self.max_attempts}")
        self.message_label.config(text="Enter your guess below!", fg='white')
        self.hint_label.config(text="💡")
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.config(state='normal')
        self.guess_button.config(state='normal')
        self.history_listbox.delete(0, tk.END)
        self.progress['value'] = 0
        self.progress['maximum'] = self.max_attempts
        
        # Add initial history message
        self.history_listbox.insert(tk.END, "--- New Game Started ---")
        self.history_listbox.insert(tk.END, f"Guess a number between {self.range_min} and {self.range_max}")
        self.history_listbox.itemconfig(tk.END, fg='#4ecca3')
        
        self.guess_entry.focus()
        
    def set_difficulty_range(self):
        """Set range and attempts based on difficulty"""
        difficulty = self.difficulty_var.get()
        
        if difficulty == "Easy":
            self.range_min = 1
            self.range_max = 50
            self.max_attempts = 15
        elif difficulty == "Medium":
            self.range_min = 1
            self.range_max = 100
            self.max_attempts = 10
        elif difficulty == "Hard":
            self.range_min = 1
            self.range_max = 200
            self.max_attempts = 7
        else:  # Expert
            self.range_min = 1
            self.range_max = 500
            self.max_attempts = 5
            
    def change_difficulty(self, event):
        """Change difficulty level"""
        if messagebox.askyesno("Change Difficulty", 
                               "Changing difficulty will start a new game. Continue?"):
            self.new_game()
        
    def make_guess(self):
        """Process the user's guess"""
        if self.game_over:
            messagebox.showinfo("Game Over", "The game is over. Start a new game!")
            return
        
        # Get guess from entry
        guess_text = self.guess_entry.get().strip()
        
        if not guess_text:
            messagebox.showwarning("Invalid Input", "Please enter a number!")
            return
        
        try:
            guess = int(guess_text)
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number!")
            self.guess_entry.delete(0, tk.END)
            return
        
        # Validate range
        if guess < self.range_min or guess > self.range_max:
            messagebox.showwarning("Out of Range", 
                                 f"Please enter a number between {self.range_min} and {self.range_max}!")
            self.guess_entry.delete(0, tk.END)
            return
        
        # Check if guess already made
        if guess in self.guesses_history:
            messagebox.showinfo("Already Guessed", 
                              f"You already guessed {guess}. Try a different number!")
            self.guess_entry.delete(0, tk.END)
            return
        
        # Record the guess
        self.attempts += 1
        self.guesses_history.append(guess)
        
        # Update UI
        self.attempts_label.config(text=f"Attempts: {self.attempts}/{self.max_attempts}")
        self.progress['value'] = self.attempts
        self.guess_entry.delete(0, tk.END)
        
        # Add to history with color
        self.add_to_history(guess)
        
        # Check the guess
        if guess == self.secret_number:
            self.handle_win()
        elif self.attempts >= self.max_attempts:
            self.handle_loss()
        elif guess < self.secret_number:
            self.message_label.config(text=f"📈 {guess} is too LOW!", fg='#f7d794')
            self.hint_label.config(text="⬆️ Try higher!")
        else:
            self.message_label.config(text=f"📉 {guess} is too HIGH!", fg='#f7d794')
            self.hint_label.config(text="⬇️ Try lower!")
            
        self.guess_entry.focus()
        
    def add_to_history(self, guess):
        """Add guess to history with color coding"""
        if guess == self.secret_number:
            color = '#4ecca3'  # Green - correct
            emoji = "✅"
        elif guess < self.secret_number:
            color = '#f7d794'  # Yellow - too low
            emoji = "⬆️"
        else:
            color = '#e94560'  # Red - too high
            emoji = "⬇️"
            
        self.history_listbox.insert(tk.END, f"{emoji} {guess} - Attempt #{self.attempts}")
        index = self.history_listbox.size() - 1
        self.history_listbox.itemconfig(index, fg=color)
        self.history_listbox.see(tk.END)
        
    def handle_win(self):
        """Handle winning scenario"""
        self.game_over = True
        time_taken = int(time.time() - self.start_time)
        
        # Calculate score
        base_score = 1000
        time_bonus = max(0, 100 - time_taken)
        attempt_bonus = (self.max_attempts - self.attempts + 1) * 50
        difficulty_multiplier = {
            "Easy": 1,
            "Medium": 2,
            "Hard": 3,
            "Expert": 5
        }
        score = (base_score + time_bonus + attempt_bonus) * difficulty_multiplier[self.difficulty_var.get()]
        self.score = int(score)
        
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
            self.high_score_label.config(text=f"🏆 High Score: {self.high_score}")
            message = f"🎉 NEW HIGH SCORE! 🎉\n\n"
        else:
            message = f"🎉 Congratulations! 🎉\n\n"
        
        # Display win message
        message += f"🎯 You found the number {self.secret_number}!\n"
        message += f"📊 Attempts: {self.attempts}\n"
        message += f"⏱️ Time: {time_taken} seconds\n"
        message += f"⭐ Score: {self.score}\n"
        message += f"🏆 High Score: {self.high_score}"
        
        self.message_label.config(text=f"🎉 YOU WIN! The number was {self.secret_number}!", fg='#4ecca3')
        self.hint_label.config(text="🎉")
        
        # Disable input
        self.guess_entry.config(state='disabled')
        self.guess_button.config(state='disabled')
        
        messagebox.showinfo("🎉 You Win!", message)
        
    def handle_loss(self):
        """Handle losing scenario"""
        self.game_over = True
        
        message = f"😢 Game Over!\n\n"
        message += f"🔢 The number was {self.secret_number}\n"
        message += f"📊 You used all {self.max_attempts} attempts"
        
        self.message_label.config(text=f"😢 Game Over! The number was {self.secret_number}", fg='#e94560')
        self.hint_label.config(text="😢")
        
        # Disable input
        self.guess_entry.config(state='disabled')
        self.guess_button.config(state='disabled')
        
        messagebox.showinfo("Game Over", message)
        
    def give_hint(self):
        """Give a hint to the player"""
        if self.game_over:
            messagebox.showinfo("Game Over", "The game is over. Start a new game!")
            return
        
        if self.secret_number % 2 == 0:
            parity = "even"
        else:
            parity = "odd"
            
        # Check if number is prime
        is_prime = True
        if self.secret_number < 2:
            is_prime = False
        else:
            for i in range(2, int(self.secret_number ** 0.5) + 1):
                if self.secret_number % i == 0:
                    is_prime = False
                    break
        
        # Check range
        range_half = (self.range_min + self.range_max) // 2
        if self.secret_number < range_half:
            range_hint = "lower half"
        else:
            range_hint = "upper half"
        
        hints = [
            f"The number is {parity}.",
            f"It's in the {range_hint} of the range.",
            f"Number of digits: {len(str(self.secret_number))}.",
        ]
        
        if is_prime:
            hints.append("It's a prime number!")
        else:
            hints.append("It's not a prime number.")
            
        if self.secret_number % 5 == 0:
            hints.append("It's divisible by 5.")
            
        if self.secret_number % 10 == 0:
            hints.append("It ends with 0.")
            
        hint_text = "💡 Hints:\n" + "\n".join(hints)
        messagebox.showinfo("Hint", hint_text)
        
    def bind_keyboard(self):
        """Bind keyboard shortcuts"""
        self.root.bind('<Return>', lambda e: self.make_guess())
        self.root.bind('<Escape>', lambda e: self.new_game())
        
    def load_high_score(self):
        """Load high score from file"""
        try:
            with open('highscore.txt', 'r') as file:
                self.high_score = int(file.read().strip())
        except:
            self.high_score = 0
            
    def save_high_score(self):
        """Save high score to file"""
        try:
            with open('highscore.txt', 'w') as file:
                file.write(str(self.high_score))
        except:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    game = GuessTheNumber(root)
    root.mainloop()