def main():
    try:
        a = int(input("Hey, Enter a valid num: "))

    except Exception as e:
        print(e)
    finally:
        print("I'm inside else")

main()