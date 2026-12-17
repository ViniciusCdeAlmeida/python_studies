def convert(text): 
    newText = text.lower()
    if(newText.find("forty two") != -1 or newText.find("42") != -1  or newText.find("forty-two") != -1):
        return "Yes"
    return "No"

def main():
    text = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
    print(convert(text))

main()