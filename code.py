def check_password(password):
    score = 0

    has_upper = False
    has_lower = False
    digit_count = 0
    has_special = False
    has_space = False

    special_chars = "@#$%&*!"

    for ch in password:

        if 'A' <= ch <= 'Z':
            has_upper = True

        elif 'a' <= ch <= 'z':
            has_lower = True

        elif '0' <= ch <= '9':
            digit_count += 1

        elif ch in special_chars:
            has_special = True

        elif ch == " ":
            has_space = True

    if len(password) >= 12:
        score += 1

    if digit_count >= 2:
        score += 1

    if has_upper and has_lower:
        score += 1

    if has_special:
        score += 1

    if not has_space:
        score += 1

    return score, digit_count, has_upper, has_lower, has_special, has_space


blacklist = ["12345678", "password", "admin123", "qwerty"]

while True:

    password = input("Enter password (or type exit): ")

    if password == "exit":
        print("Program ended")
        break

    if password in blacklist:
        print("Very dangerous password!")
        print("Score: 0 / 5")
        print("-------------------")
        continue

    score, digit_count, has_upper, has_lower, has_special, has_space = check_password(password)

    print("Score:", score, "/5")

    if score == 5:
        print("Ultra Secure")
    elif score >= 3:
        print("Strong")
    elif score >= 1:
        print("Weak")
    else:
        print("Dangerous")

    print("Suggestions:")

    if len(password) < 12:
        print("- Use at least 12 characters")

    if digit_count < 2:
        print("- Add at least 2 numbers")

    if not (has_upper and has_lower):
        print("- Use both uppercase and lowercase letters")

    if not has_special:
        print("- Add special characters like @ # $ %")

    if has_space:
        print("- Remove spaces")

    print("-------------------")