import random

CARDS = [
    ("夕陽", "晚霞落得慢"),
    ("海風", "微風吹過鏡頭"),
    ("底片", "留住一個節奏"),
]


def main():
    pairs = CARDS * 2
    random.shuffle(pairs)
    revealed = [False] * len(pairs)
    shifted = [False] * len(pairs)
    score = 10

    while not all(revealed):
        print("\n目前牌面：", end=" ")
        for i, (base, alt) in enumerate(pairs):
            if not revealed[i]:
                label = f"[{i + 1}]"
            elif shifted[i]:
                label = f"【{alt}】"
            else:
                label = f"【{base}】"
            print(label, end="  ")
        print(f"\n分數：{score}")

        a = int(input("選擇第一張牌編號（1-6）：")) - 1
        b = int(input("選擇第二張牌編號（1-6）：")) - 1

        if pairs[a][0] == pairs[b][0]:
            revealed[a] = revealed[b] = True
            shifted[a] = shifted[b] = True
            score += 3
            print("配對成功！畫面轉場 +3 分")
        else:
            score -= 1
            print("配對失敗！-1 分")

    print(f"\n完成！最終分數：{score}")


if __name__ == "__main__":
    main()
