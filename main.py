import random

CARDS = [
    ("夕陽", "晚霞落得慢"),
    ("海風", "微風吹過鏡頭"),
    ("底片", "留住一個節奏"),
]


def main():
    deck = [c[0] for c in CARDS] * 2
    random.shuffle(deck)
    revealed = [False] * len(deck)
    score = 10

    while not all(revealed):
        print("\n目前牌面：", end=" ")
        for i, ok in enumerate(revealed):
            label = deck[i] if ok else f"[{i + 1}]"
            print(label, end="  ")
        print(f"\n分數：{score}")

        a = int(input("選擇第一張牌編號（1-6）：")) - 1
        b = int(input("選擇第二張牌編號（1-6）：")) - 1

        if deck[a] == deck[b]:
            revealed[a] = revealed[b] = True
            score += 3
            print("配對成功！+3 分")
        else:
            score -= 1
            print("配對失敗！-1 分")

    print(f"\n完成！最終分數：{score}")


if __name__ == "__main__":
    main()
