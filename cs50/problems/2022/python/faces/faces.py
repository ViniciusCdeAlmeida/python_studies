def convert(text): 
    if text.find(":)") != -1:
        text = text.replace(":)", "🙂")
    if(text.find(":(") != -1):
        text = text.replace(":(", "🙁")
    return text

def main():
    text = input("")
    print(convert(text))

main()