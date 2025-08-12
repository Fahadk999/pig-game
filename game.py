import random as rd

MAXPOINTS = 50

def rolldice(rolls):
    total = []
    for _ in range(rolls):
        n = rd.randint(1, 6)
        if n != 1:
            total.append(n)
        else:
            print("Oops! You rolled a 1...")
            return 0
    return sum(total)

def main():
    player_points, comp_points = 0, 0
    print("---------- Welcome to PIG Game ----------")
    print(f"Reach {MAXPOINTS} points before the computer to win!")
    print("If you roll a 1, your points for that turn become 0!")
    print("------------------------------------------")

    while player_points < MAXPOINTS and comp_points < MAXPOINTS:
        
        try:
            roll = int(input("How many dice do you want to roll? "))
        except ValueError:
            print("❌ Please enter a valid number of dice!")
            continue

        player_roll = rolldice(roll)
        print("🎲 You rolled points:", player_roll)
        player_points += player_roll
        print("📊 Your total points:", player_points)

        if player_points >= MAXPOINTS:
            break  

        # Computer's turn (aggressive if losing)
        if comp_points < player_points:
            rn = rd.randint(3, 6)  # more dice if losing
        else:
            rn = rd.randint(1, 3)  # safer if winning

        print(f"\n💻 Computer is rolling {rn} dice(s)...")
        comp_roll = rolldice(rn)
        print("💻 Computer rolled points:", comp_roll)
        comp_points += comp_roll
        print("📊 Computer total points:", comp_points)
        print("------------------------------------------")

    if player_points >= MAXPOINTS and comp_points >= MAXPOINTS:
        print("\n🤝 It's a tie!\n")
    elif player_points >= MAXPOINTS:
        print("\n🎉 You win!\n")
    else:
        print("\n💻 Computer wins!\n")

main()
