# 39. MINI CHATBOT
bot = {
    "salom": "Salom!",
    "ism": "Men chatbotman",
    "qalesan": "Yaxshi 🙂"
}

while True:
    msg = input()
    if msg == "exit":
        break
    print(bot.get(msg, "Tushunmadim"))
