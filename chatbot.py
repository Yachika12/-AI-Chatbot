#Rule based AI Python ChatBot
import datetime
import time
#ask user's  name 
name=input("Welcom! Enter your name:",)
#ask current hours
presentHour=datetime.datetime.now().hour
#Greeting according time 
if 5 <= presentHour <= 11:
    print("Good Morning!",name)
elif 11 <= presentHour <=17:
    print("Good Afternoon:",name)
elif 17 <= presentHour <= 20:
    print("Good Evening!",name)
else:
    print("GoodNight!",name)
print("Namaste! welcome Your Buddy Chatbot")
print ("I am your personal assistant, here to help you with your daily tasks and provide information on various topics.How can I assist you today?")
# Chatbot memory creation[disctionary of responses]
responses={
    "hello":"Hi, Welcome, How can help you?",
    "how are you":"I am very fine.Thnak you",
    "who are you":"I am smart AI chatbot",
    "motivate me":"keep going .Every bug of your project make you a better developer ",
    "happy":"Greate to here that"
}
#method/funcation you get response of chatbot 
def getResponseOfBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return "I am not abel to tell that you .I am still learning mode"
#take user input 
while True:
    userInput=input("Please ask you question:")
    if "bye" in userInput.lower():
        print("Bot response:",responses["bye"])
        break
    reply=getResponseOfBot(userInput)
    print("Bot Response",reply)


