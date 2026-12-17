def convert(text): 
    total = 0
    value = text.strip().split()
    
    x = float(value[0])
    y = value[1]
    z = float(value[2])
    if(y == "+"):
        total  = ( x + z )
    if(y == "/"):
        total  = ( x / z )
    if(y == "-"):
        total  = ( x - z )
    if(y == "*"):
        total  = ( x * z ) 
    return total

def main():
    text = input("Expression: ")
    print(float(convert(text)))

main()