import time

menu = """
╔═══════════════════════════╗
║          M E N U          ║
╠═══════════════════════════╣
║                           ║
║   [1] START GAME          ║
║   [2] OPTIONS             ║
║   [3] EXIT                ║
║                           ║
╚═══════════════════════════╝
"""

while True:
    print(menu)
    textinp1 = input("C H O I C E: ")

    if textinp1 == "1":
        print("OK")
    elif textinp1 == "2":
        print("Coming soon..")
        time.sleep(1)
        continue
    elif textinp1 == "3":
        print("goodbye...")
        break
        timesleep(1)
    else:
        print("WTF?")
        time.sleep(1)
        continue
    width = 30
    for i in range(101):
        filled = int(width * i / 100)
        bar = "█" * filled + "-" * (width - filled)
        print(f"\rСтатус: [{bar}] {i}%", end="", flush=True)
        time.sleep(0.05)

    print("\rПроцесс успешно завершен!      \n")
    time.sleep(2)