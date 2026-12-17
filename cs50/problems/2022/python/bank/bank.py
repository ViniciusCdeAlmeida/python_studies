def convert(text): 
    newText = text.lower()
    if "hello" in newText:
        return "$0"
    if(newText.startswith("h")):
        return "$20"
    return "$100"

def main():
    text = input("File name: ")
    print(convert(text))

main()