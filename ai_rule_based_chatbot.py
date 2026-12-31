
import datetime
import time


name= input("welcome!,PLease enter your name:")
presentHour=datetime.datetime.now().hour

if 5<=  presentHour <=11:
    print("Good morning",name)
elif 11 <= presentHour <=17:
    print("Good afternoon",name)
elif 17<= presentHour <=20:
    print("Good evening",name)
else:
    print("Good night",name)      

print("Namaste! Welcome to your chatbot")
print("you can ask me basic questions,Type 'bye' to exit from bot")


#chatbot memory creation  [dictionary of responses]

responses={
    "hello":"hello! how can I help you ?",
    "good morning":"Good morning!Have a nice day.",
    "who are you":"I am a simple chatbot .",
    "how are you":"I am doing great! Thankyou for asking",
    "what is python?":"python is a popular programming language used in AI,machine learning,web development aand aoutomation.",
    "how old are you?":"I don't have age.I am a chatbot",
    "bye":"Thankyou for visiting"
}  


#function to get responseof chatbot

def getResponseOfBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return"Sorry ,I am stilll learning."


#take user input
while True:
    userInput=input("Please ask your question:")
    reply=getResponseOfBot(userInput)
    print("Bot response:",reply)

    if "bye" in userInput.lower():
         break
