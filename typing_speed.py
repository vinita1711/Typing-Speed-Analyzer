import time
import random
sentences = ["python is a powerfull programming language","Practice typing daily to improve your speed", "Artificial intelligence is changing the future","Coding helps students develop logical thinking", "Techonlogy is growing very fast in the modern world"]
text = random.choice(sentences)
print("Typing Speed Test\n")
print("Type the following sentence:\n")
print(text)

input("Press Enter when you are ready..")
start_time = time.time()
typed_text = input("\n Start typing:\n")
end_time = time.time()
#time calculation
time_taken = end_time - start_time

#words per minute
words = len(typed_text.split())
wpm = (words / time_taken)*60

#accuracy check
correct_chars = 0 
for i in range(min(len(text),len(typed_text))):
    if text[i] == typed_text[i]:
        correct_chars += 1

accuracy = (correct_chars / len(text))* 100

print("\nResult")
print("Time taken:", round(time_taken, 2) ,"seconds")
print("Typing speed:" , round(wpm,2), "WPM")
print("Accurany:" , round(accuracy,2),"%")