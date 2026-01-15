**Description:**
This project is a desktop GUI application designed to help improve vocabulary through active recall. Based on the principles of "Spaced Repetition," the app presents the user with a French word, waits for a 3-second delay, and then "flips" the card to reveal the English translation. These words aren’t just collected at random, I scraped and ranked them by frequency of occurrence in French cinema/TV. Also, the app keeps track of the user’s progress: when a user marks a word as "Known," it is permanently removed from the study deck (saved to a local CSV database), ensuring that study sessions focus only on unknown terms.

**Purpose of project:**
I have always had a strong personal interest in learning French, but I found the process of using physical flashcards to be extremely inefficient. My deck would quickly become cluttered with words I had already mastered, forcing me to waste time shuffling through them to find the ones I struggled with. I built this project to solve that specific inefficiency. I wanted a program that would handle the sorting logic for me, automatically filtering out the easy words, so I could focus 100% of my study time on learning new material.

**Tech Stack:**
Language: Python
Data Analysis: Pandas (DataFrame manipulation, CSV I/O)
GUI: Tkinter

**Difficulties:**
A major technical hurdle was the card-flipping timer. If I clicked "Next" rapidly, multiple timers would run in the background, causing the card to flip randomly. I implemented a state check using window.after_cancel(), which taught me the importance of managing event loops in GUI applications.

**Changes for the future:**
I plan to add the Google Text-to-Speech API to pronounce the words aloud, helping me be able to listen and speak the language properly as well.
