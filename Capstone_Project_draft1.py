import random
# TO-DO
# - 1st guess = 1000 points 
# - 2nd guess = 500 points
# - didnt get = 0 points 
#4. save scores to database and to thier player name for leaderboard 

#print(qna["1"]["question"])#asks what the caitol of peru is
#print(qna["1"]["answer"]) # gets the answer to the question
#format to print things 
qna = {
    "1":{"question":"What is the Capital of Peru?", "answer":"LIMA", "hint":"It starts with the letter L"},
    "2":{"question":"What team won Valorant Champions Shanghai 2026?", "answer":"LOUD", "hint":"They are from Brazil"},
    "3":{"question":"What is the Capital of Japan?", "answer":"TOKYO", "hint":"The city is in the general center of japan"},
    "4":{"question":"Who painted the Mona Lisa?", "answer":"LEONARDO DA VINCI", "hint":"He also painted the Salvator Mundi"},
    "5":{"question":"What is the currency of japan?", "answer":"YEN", "hint":"it is not yuan"},
    "6":{"question":"What is the largest mammal in the world?", "answer":"BLUE WHALE", "hint":"the animal lives in the ocean"},
    "7":{"question":"How many strings does a guitar have?", "answer":"SIX", "hint":"it is less than EIGHT"},
    "8":{"question":"Who won The Finals Grand Major 2026?", "answer":"NIGHTMARE", "hint":"#FEARTHE____"},
    "9":{"question":"What language has the most native speakers worldwide?", "answer":"MANDARIN", "hint":"It is an asian language"},
    "10":{"question":"Which Sport uses a shuttlecock?", "answer":"BADMINTON", "hint":"it is a not very mainstream sport"},
    "11":{"question":"Longest River in the world?", "answer":"NILE RIVER", "hint":"it is located in egypt"},
    "12":{"question":"Which Plant is known as the Red Planet?", "answer":"MARS", "hint":"this is the first planet planned to colonize"},
    "13":{"question":"Which team won the 2026 NBA Finals?", "answer":"NEW YORK KNICKS", "hint":"they are located in new york"},
    "14":{"question":"Who is the only MLB Player in the 50-50 club?", "answer":"SHOHEI OHTANI", "hint":"They play for the dodgers"},
    "15":{"question":"What gas to plants take in to make food?", "answer":"CARBON DIOXIDE", "hint":"they take this in and then return oxygen"},
    "16":{"question":"What is the capitol of Canada?", "answer":"OTTAWA", "hint":"it is not Ontario"},
    "17":{"question":"What is the only country that the seperation of church and state is not applicable?", "answer":"VATICAN CITY", "hint":"It is located in Europe"},
    "18":{"question":"What is the largest ocean in the world?", "answer":"PACIFIC OCEAN", "hint":"It is not the atlantic ocean"},
    "19":{"question":"In Soccer how many players are on the field at a time", "answer":"ELEVEN", "hint":"It is less than THIRTEEN"},
    "20":{"question":"What is the hardest natural substance on earth?", "answer":"DIAMOND", "hint":"Married couples wear this on their ring finger"},
    "21":{"question":"How many ounces are in a pound?", "answer":"SIXTEEN", "hint":"it is not TWELVE or EIGHT"},
    "22":{"question": "What is the capital of Italy?", "answer": "ROME", "hint":"it is not Sicily"},
    "23":{"question": "How many legs does a spider have?", "answer": "EIGHT", "hint":"It is an even number"},
    "24":{"question": "What planet is closest to the Sun?", "answer": "MERCURY", "hint":"It is also a Element on the periodic table"},
    "25":{"question": "What is the capital of Egypt?", "answer": "CAIRO", "hint":"it rhymes with spyro"},
    "26":{"question": "How many chambers are in the human heart?", "answer": "FOUR", "hint":"it is an even number"},
    "27":{"question": "What is the largest country by land area?", "answer": "RUSSIA", "hint":"It is not china"},
    "28":{"question": "What is the chemical symbol for sodium?", "answer": "NA", "hint":"na im good no hint for you"},
    "29":{"question": "What is the capital of Germany?", "answer": "BERLIN", "hint":"They had a wall in the city that got taken down a long time ago"},
    "30":{"question": "Who was the first person to walk on the Moon?", "answer": "NEIL ARMSTRONG", "hint":"his first name and last initial backwards is ALIEN"},
    "31":{"question": "What is the main ingredient in guacamole?", "answer": "AVOCADO", "hint":"its green and has a big pit"},
}
#dictionary has all questions answers and hints with each section being defined by a number in a nested dictionary
#call the number to get each question, answer, and hint





def ask_trivia(): #run this 3 times 
    random_number = random.randint(1, 31) #fix line
    print(qna[f"{random_number}"]["question"])
    guess = input("answer here: ")
    answer = qna[f"{random_number}"]["answer"]
    if answer == guess.upper():
        print("Correct Answer! 1000 points")
        return 1000 #returns the score they gain
    elif answer != guess.upper():
        print("Incorrect answer, try again with a hint")
        print((qna[f"{random_number}"]["hint"]))
        guess = input("answer here: ")
        if answer == guess.upper():
            print("Correct Answer! 500 points")
            return 500 #returns the score they gain
        else:
            print("incorrect again, No points :(")
            return 0 #returns the score they gain
score = 0
score = score + ask_trivia()
score = score + ask_trivia()
score = score + ask_trivia()
print(f"your score is {score}") #prints final score for the player that just played

