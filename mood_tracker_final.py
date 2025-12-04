import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 
import random 
from datetime import datetime 

class MoodTracker():
    """A class to track, analyze, and display daily mood journal entries.

        Attributes: 
        ----------
        date (list) : List of dates corresponding to each entry
        mood_score (list) : List of mood scores (1-10) for each entry 
        notes (list) : List of additional notes for each day
    """
        
    def __init__(self):
        """Initializes empty lists to store the data the user inputs 
        """
        self.date = []
        self.mood_score = []
        self.notes = []

    def report_date(self, date):
        """Collects and validates a date to input to the string
        
        Parameters
        ----------
        date (str) : string of numbers (date in DD-MM-YYYY format)

        Returns
        -------
        boolean : True if valid date added, False if not 
        Reference for .strptime(): https://www.geeksforgeeks.org/python/python-datetime-strptime-function/ 
        Used strptime to validate the date is in correct format (vs strftime later on to format the date)
        """
 
        try:
        # Validates entered date and appends if correct
                datetime.strptime(date, '%m-%d-%Y')
                self.date.append(date)
                return True   
        # Accounts for non-numeric input 
        except ValueError:
            print('Invalid format')
            return False 

    def get_date(self):
        """Returns list of stored dates
        
        Returns
        -------
        self.date: list containing date strings
        Created for extra testing measures (to see if data is appended to list)
        Referred to Lecture 16
        """

        return self.date

    
    def report_mood(self, mood):
        """Add mood score and test for integer 
        
        Parameters 
        ----------
        mood : int, user-input number (will convert to int)
        Returns
        -------
        boolean : True if user entered valid number, False for other cases 
        Appends to list 
        """
        
        try:
            # Turns mood into integer 
            mood = int(mood)
            if mood <= 10 and mood >= 1:
                self.mood_score.append(mood) 
                return True 
            else:
                print('Please enter a valid number')
                return False 
        # Accounts for non-numeric value
        except:
            print('Please enter a number')
            return False 
    
    def get_mood_score(self):
        """Returns list of stored date
        
        Returns
        -------
        self.mood_score : list containing mood integers 
        """
        
        return self.mood_score
        
    def report_notes(self, notes):
        """Asks user for journal entry 

        Parameters:
        ----------
        notes : string (journal entry)

        Returns
        ------
        boolean : True (because notes are optional, will always be True)
        Appends to list self.notes 
        """
        
        self.notes.append(notes)
        return True 
        
    def get_report_notes(self):
        """Returns list of stored date
        
        Returns
        -------
        self.notes : list containing mood integers 
        """
        
        return self.notes

    # Generating fake data if necessary 
    def date_generator(self, num_of_days):
        """Generating random fake date, mood scores, and mood notes upon user call based on either random/provided options 

        Paramters 
        --------
        num_of_days : int, tells function how many sets of data to create 

        Returns
        -------
        self.date : list of days based off of the range 
        self.mood_score : list of mood scores 
        self.notes : list of notes 
        Reference for creating date range: https://pandas.pydata.org/docs/reference/api/pandas.date_range.html
        """
        
        date_range = pd.date_range('2025-01-13', periods = num_of_days, freq='D')

        # Creating set of notes stored in lists 
        positive_notes = ['Great day! Finished everything I needed to do.',
        'Today was awesome and exciting! I had a lot of fun with friends.',
        'I had a lot of fun hanging out with friends. My pets were so cute today too!',
        'I am so proud of the work that I accomplished!'
        ]
    
        negative_notes = ['Today was extremely tiring. I just want to go to sleep.',
        'I had a difficult day and my tests were pretty hard. I hope I did well.',
        'Today was a meh day. I didn\'t do much and just feel tired and kind of disappointed.',
        'Wasn\'t very motivated today. It was fine. Hoping to do better tomorrow.'
        ]

        # References for random methods: 
        # https://www.w3schools.com/python/ref_random_randint.asp       
        # https://www.w3schools.com/python/ref_random_choice.asp
        for date in date_range:
             # Using strftime() to make sure date is formatted in desired format 
            date_str = date.strftime('%m-%d-%Y')
            mood = random.randint(1, 10)

            if mood <= 5:
                notes = random.choice(positive_notes)
            else:
                notes = random.choice(negative_notes)

            # Adding data to lists 
            self.date.append(date_str)
            self.mood_score.append(mood)
            self.notes.append(notes)

    
#This is where the analysis starts 
    def analyze_data(self):
        """Analyze collected lists (mean, min, max mood scores)
            Prints analysis results, displays plots
            Gives suggestion based on low_mood_score count
            
            Returns
            -------
            boolean : True (if everything was executed) 
        """

        df = pd.DataFrame({'Date': self.date, 'Reported mood' : self.mood_score, 'Additional Notes' : self.notes})
   
        mean_mood = df['Reported mood'].mean()
        print('Your mean mood rating is ' + str(mean_mood))

        # Reference for indexing in pandas:
        # https://www.geeksforgeeks.org/pandas/indexing-and-selecting-data-with-pandas/ 
        
        # Finding the days corresponding to highest/lowest moods and printing 
        best_day = df.loc[df['Reported mood'] == df['Reported mood'].max(), 'Date'].iloc[0]
        print(str(best_day) +  ' was a great day for you!')

        worst_day = df.loc[df['Reported mood'] == df['Reported mood'].min(), 'Date'].iloc[0]
        print(str(worst_day) + ' didn\'t go so well for you :( ')

        # Plotting graph reference for x-axis layout (.tight_layout())
        # https://www.tutorialspoint.com/adjusting-the-spacing-between-the-edge-of-the-plot-and-the-x-axis-in-matplotlib
        plt.plot(df['Date'], df['Reported mood'], linewidth = 2)
        plt.xlabel('Date')
        plt.ylabel('Mood Rating')
        plt.title('Mood Rating vs Date')
        plt.tight_layout()
        plt.show()

        # Initializing counter to keep track of low mood instances 
        low_mood_count = 0 
        for num in self.mood_score:
            if num <= 5:
                low_mood_count += 1

        # Providing recommendation based on low_mood_count number 
        if low_mood_count > 0:
            print('You had ' + str(low_mood_count) + ' instances of low mood this week. Consider doing some self-care!')
        else:
            print('Seems like this week wasn\'t too bad! Keep it up.')
            
        # Added return for testing-should return True if everything worked 
        return True 
        
    def word_analysis(self):
        """Analyzing the mood of journal entries by checking for select words

        Returns
        ------
        Dictionary with requested values:
        positive count = int (instances of positive notes)
        negative count = int (instances of negative notes)
        mood analysis = string of analysis 
        """

        # Lists with positive/negative words to look for in notes 
        positive_words = ['fun', 'excited', 'great', 'proud', 'amazing', 'awesome', 'fine']
        negative_words = ['horrible', 'miserable', 'sad', 'annoying', 'tired', 'sleepy']

        # Initializing counters
        positive_counter = 0 
        negative_counter = 0

        # Making sure that notes are all in same case 
        for note in self.notes:
            note_lower = note.lower()

            for word in positive_words:
                if word in note_lower:
                    positive_counter += 1 
                
            for word in negative_words:
                if word in note_lower:
                    negative_counter += 1 

        if positive_counter > negative_counter:
            mood_analysis = 'Your notes are pretty positive'
        elif negative_counter > positive_counter:
            mood_analysis = 'Your notes are pretty negative'
        else:
            mood_analysis = 'Your notes are pretty balanced'

        # Returning values that can be checked during testing
        return {'positive word count' : positive_counter, 'negative word count' : negative_counter, 'mood analysis' : mood_analysis}

    def length_to_mood_correlation(self):
        """Creates graph of note length to mood score correlation 
            Displays plot and prints result
            
        Returns
        ------
        output = str (describing correlation between mood and note length) 
        """
        
        df = pd.DataFrame({'Date': self.date, 'Reported mood' : self.mood_score, 'Additional Notes' : self.notes})

        # Calculating the characters in 'Additional Notes' to use for correlation coefficient 
        # Reference for str.len() method:
        # Used: https://pandas.pydata.org/docs/reference/api/pandas.Series.str.len.html 
        df['note_length'] = df['Additional Notes'].str.len()

        plt.scatter(df['note_length'], df['Reported mood'])
        plt.xlabel('Note Length')
        plt.ylabel('Mood Score')
        plt.title('Mood Score vs Note Length')
        plt.tight_layout()
        plt.show()

        # Correlation coefficient method reference:
        # https://www.geeksforgeeks.org/python/how-to-calculate-correlation-between-two-columns-in-pandas/ 
        correlation_coefficient = df['note_length'].corr(df['Reported mood'])
        print(str(correlation_coefficient) + ' is how strongly your note length correlates with your mood.')
              
        # Priting analysis based on correlation coefficient value 
        if correlation_coefficient >= 0.5:
            output = 'Longer notes tend to correlate with better moods! Anything above 0.5 is pretty strong.'
        elif correlation_coefficient <= -0.5:
            output = 'Shorter notes tend to correlate with better moods! Anything below -0.5 is pretty strong.'
        else:
            output = 'There doesn\'t seem to be a strong correlation between mood score and note length.'
        # Returns a string 
        return output 


