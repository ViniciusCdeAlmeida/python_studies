 

def main():
    text = input("What time is it? ")
    clock = ((convert(text)))
    text.strip().lower() 
    if("a.m." in text):
        if(clock >= 7 and clock <= 8):
            print("breakfast time")
        if(clock >= 12 and clock <= 13):
            print("lunch time")
    if("p.m." in text):
        if(clock >= 6 and clock <= 7):
            print("dinner time")
    else:
        if(clock >= 7 and clock <= 8):
            print("breakfast time")
        if(clock >= 12 and clock <= 13):
            print("lunch time")
        if(clock >= 18 and clock <= 19):
            print("dinner time")
    return ""


def convert(time): 
    hours, minutes = time.split(":") 
    clock = float(int(hours) + float(int(minutes) / 60))

    return clock


if __name__ == "__main__":
    main()