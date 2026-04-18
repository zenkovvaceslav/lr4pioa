def s_calculator(path1, path2):
    try:
        with open(path1, "r") as f:
            s1 = {int(x) for x in f.read().split()}
        with open(path2, "r") as f:
            s2 = {int(x) for x in f.read().split()}
    except Exception as e:
        print("Ошибка", e)
        return

    print("s1:", s1)
    print("s2:", s2)

    while True:
        print("\nОперации:")
        print("1 - Объединение (s1 s2)")
        print("2 - Инверсия (s1)")
        print("3 - Пересечение (s1 s2)")
        print("0 или exit выход")

        a = input()

        if a in ("0", "exit"):
            break

        if a == "1":
            print(s1 | s2)
        elif a == "2":
            print(s1 ^ {1,2,3,4,5,6,7,8,9,10})
        elif a == "3":
            print(s1 & s2)
        else:
            print("0, exit или 1–3.")
if __name__ == "__main__":
    s_calculator("s1.txt", "s2.txt")