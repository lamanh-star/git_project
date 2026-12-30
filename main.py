import random

CARDS = [
    ("夕陽", "晚霞落得慢"),
    ("海風", "微風吹過鏡頭"),
    ("底片", "留住一個節奏"),
]


def ask_card_index(prompt, revealed, allow_redeem=False):
    while True:
        raw = input(prompt).strip()
        if allow_redeem and raw == "0":
            return -1
        if not raw.isdigit():
            print("請輸入有效數字。")
            continue
        idx = int(raw) - 1
        if idx < 0 or idx >= len(revealed):
            print(f"請輸入 1 到 {len(revealed)} 之間的編號。")
            continue
        if revealed[idx]:
            print("這張牌已經翻開，請選其他牌。")
            continue
        return idx


def build_story(pairs, revealed):
    seen = []
    for i, (_, alt) in enumerate(pairs):
        if revealed[i] and alt not in seen:
            seen.append(alt)
    return " — ".join(seen)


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
        print(f"\n分數：{score}（輸入 0 可扣 2 分翻開一張牌）")

        a = ask_card_index("選擇第一張牌編號（1-6，或 0 兌換）：", revealed, allow_redeem=True)
        if a == -1:
            if score < 2:
                print("分數不足 2 分，無法兌換。")
                continue
            score -= 2
            hidden = [i for i, ok in enumerate(revealed) if not ok]
            pick = hidden[0]
            revealed[pick] = True
            shifted[pick] = True
            print(f"已兌換翻開第 {pick + 1} 張：{pairs[pick][1]}")
            continue

        b = ask_card_index("選擇第二張牌編號（1-6）：", revealed, allow_redeem=False)
        if a == b:
            print("不能選擇同一張牌，請重新開始本回合。")
            continue

        if pairs[a][0] == pairs[b][0]:
            revealed[a] = revealed[b] = True
            shifted[a] = shifted[b] = True
            score += 3
            print("配對成功！畫面轉場 +3 分")
        else:
            score -= 1
            print("配對失敗！-1 分")

    story = build_story(pairs, revealed)
    print(f"\n故事分鏡：{story}")
    print(f"最終分數：{score}")


if __name__ == "__main__":
    main()
