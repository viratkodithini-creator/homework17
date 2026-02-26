# =====================================================
#              C I R C L E   O S   v1.0
#        Ultimate No-Install God Tier Edition
# =====================================================

import math
import os
import time

# ---------- Core Math ----------
def circumference(r):
    return 2 * math.pi * r

def area(r):
    return math.pi * r * r

# ---------- Visual ASCII Circle ----------
def draw_circle(radius):
    size = int(radius)
    print("\nRendering ASCII Circle...\n")
    for y in range(-size, size + 1):
        for x in range(-size, size + 1):
            if x*x + y*y <= radius*radius:
                print("*", end="")
            else:
                print(" ", end="")
        print()

# ---------- Loading Animation ----------
def loading():
    print("\nBooting Circle Engine", end="")
    for _ in range(5):
        time.sleep(0.3)
        print(".", end="")
    print("\n")

# ---------- Clear Screen ----------
def clear():
    os.system("cls")  # Windows clear command

# ---------- Main Menu ----------
def main():
    while True:
        clear()
        print("====================================")
        print("         👑  CIRCLE  OS  👑        ")
        print("====================================")
        print("1. Calculate Circle")
        print("2. Multi-Calculate Mode")
        print("3. ASCII Circle Visualizer")
        print("4. Exit")
        print("====================================")

        choice = input("Select option: ")

        if choice == "1":
            loading()
            try:
                r = float(input("Enter radius: "))
                if r <= 0:
                    print("Radius must be positive.")
                else:
                    print("\nResults:")
                    print(f"Circumference : {circumference(r):.8f}")
                    print(f"Area          : {area(r):.8f}")
            except:
                print("Invalid input.")
            input("\nPress Enter to continue...")

        elif choice == "2":
            loading()
            try:
                count = int(input("How many circles? "))
                for i in range(count):
                    r = float(input(f"Radius #{i+1}: "))
                    print(f"  -> Circumference: {circumference(r):.6f}")
                    print(f"  -> Area: {area(r):.6f}\n")
            except:
                print("Invalid input.")
            input("Press Enter to continue...")

        elif choice == "3":
            loading()
            try:
                r = float(input("Enter radius for ASCII circle: "))
                if r > 0:
                    draw_circle(r)
                else:
                    print("Radius must be positive.")
            except:
                print("Invalid input.")
            input("\nPress Enter to continue...")

        elif choice == "4":
            print("\nShutting down Circle OS...")
            time.sleep(1)
            break

        else:
            print("Invalid choice.")
            time.sleep(1)

if __name__ == "__main__":
    main()