def minion_game(string):
    kevin_score = 0
    stuart_score = 0

    for i in range(len(string)):
        if string[i] in "AEIOU":
            possible_substr = len(string) - i
            kevin_score += possible_substr

        else:
            possible_substring = len(string) - i
            stuart_score += possible_substring


    if kevin_score == stuart_score:
        print("Draw.....")

    elif kevin_score > stuart_score:
        print(f"Kevin : {kevin_score}")

    else:
        print(f"Stuart : {stuart_score}")


if __name__ == '__main__':
    s = input("Enter the string: ")
    minion_game(s)
