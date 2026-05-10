def scores():
    pass_count = 0
    fail_count = 0

    for number in range(1, 16):
        scores_input = int(input(f"Enter your scores {number}: "))

        if scores_input >= 45:
            print("Pass")
            pass_count += 1
        else:
            print("Fail")
            fail_count += 1

    

    print(pass_count)
    print(fail_count)

scores()

