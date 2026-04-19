# Input speech

print("Input speech here: ")

speech = input()
print()

  

#Split speech into sentences

speech_splitted = speech.split(". ")

speech_length = len(speech_splitted)

for i in range(speech_length):
    speech_splitted[i] = speech_splitted[i].rstrip(". ") + ". "

  

#Output speech splitted

print("Here's your speech: \n")

for i in range(speech_length):
    print(speech_splitted[i] + "\n")