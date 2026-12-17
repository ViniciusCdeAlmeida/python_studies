def convert(text): 
    newText = text.lower().strip()
    if newText.endswith(".gif")  or newText.endswith(".png"):
        return f"image/{newText.split('.')[-1]}"
    if  newText.endswith(".jpg") or newText.endswith(".jpeg") :
        return  "image/jpeg"
    if newText.endswith(".zip"):
        return  "application/zip"
    if newText.endswith(".pdf") or newText.endswith(".PDF"):
        return  "application/pdf"
    if newText.endswith(".txt"):
        return "text/plain"
    if "." not in newText:
        return "application/octet-stream"
    return "application/octet-stream"

def main():
    text = input("File name: ")
    print(convert(text))

main()