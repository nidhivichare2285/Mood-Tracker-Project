from mood_tracker_final import MoodTracker

def test_initialization():
    tracker = MoodTracker()
    assert tracker.date == []
    assert tracker.mood_score == []
    assert tracker.notes == []

def test_date_valid():
    tracker = MoodTracker()
    assert tracker.report_date('01-02-2003') == True
    assert tracker.get_date() == ['01-02-2003']

    assert tracker.report_date('2025-02-09') == False 
    assert tracker.get_date() == ['01-02-2003']

def test_mood_score_valid():
    tracker = MoodTracker()
    assert tracker.report_mood(1) == True
    assert tracker.get_mood_score() == [1] 
    
    assert tracker.report_mood(12) == False
    assert tracker.report_mood('hello') == False 
    assert tracker.get_mood_score() == [1]

def test_notes_valid():
    tracker = MoodTracker()
    assert tracker.report_notes('Test') == True 
    assert tracker.get_report_notes() == ['Test']

def test_date_generator():
    tracker = MoodTracker()
    tracker.date_generator(2)

    assert len(tracker.get_date()) == 2
    assert len(tracker.get_mood_score()) == 2
    assert len(tracker.get_report_notes()) == 2
    
def test_word_analysis():
    tracker = MoodTracker()
    tracker.report_notes('It was a great day! Had fun with friends.')
    tracker.report_notes('Feeling sad today.')
    results = tracker.word_analysis()

    assert results['positive word count'] == 2 
    assert results['negative word count'] == 1 
    assert results['mood analysis'] == 'Your notes are pretty positive' 

def test_length_to_mood_validity():
    tracker = MoodTracker()

    tracker.report_date('01-02-2025')
    tracker.report_mood(5)
    tracker.report_notes('This is a great and amazing day so I\'m remembering with a note!')

    tracker.report_date('02-02-2022')
    tracker.report_mood(2)
    tracker.report_notes('This was an awful day!')

    output = tracker.length_to_mood_correlation()

    assert output == 'Longer notes tend to correlate with better moods! Anything above 0.5 is pretty strong.'

    tracker1 = MoodTracker()
    
    tracker1.report_date('01-02-2025')
    tracker1.report_mood(5)
    tracker1.report_notes('This is a great day!')

    tracker1.report_date('02-02-2022')
    tracker1.report_mood(2)
    tracker1.report_notes('This was an awful day! I was so tired and everything went wrong.')

    output = tracker1.length_to_mood_correlation()

    assert output == 'Shorter notes tend to correlate with better moods! Anything below -0.5 is pretty strong.'



