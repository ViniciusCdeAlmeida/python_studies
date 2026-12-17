def convert(text):  
    return int(text) * pow(300000000,2)

def main():
    text = input("m: ")
    print(f"E: ${int(convert(text))}")

main() 