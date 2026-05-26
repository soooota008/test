import random
janken_hands=['グー','チョキ','パー']
player_hp=3
computer_hp=3
potion_count=1
print('🔥じゃんけんバトル開始🔥')
while player_hp>0 and computer_hp>0:
    print(f"\n【体力】あなた:{'💖'*player_hp}　　|相手:{'💖'*computer_hp}")
    print(f"【道具】回復薬の残り{potion_count}個（「回復」と入力で使用可能）")
    player_hand=input('出す手を入力して（グー・チョキ・パー・回復）：')

    if player_hand=='回復':
        if potion_count>0:
            player_hp=player_hp+1
            potion_count=potion_count-1
            print('薬草を使って体力が１回復した！🍃')
            continue
        else:
            print('薬草はもうありません✖')
            continue

    if player_hand not in janken_hands:
        print('正しい手を入力してください！')
        continue

    computer_hand=random.choice(janken_hands)
    print('ーーーーーーー結果ーーーーーーー')
    print(f"コンピュータの手:{computer_hand}")
    print(f"あなたの手:{player_hand}")

    if player_hand==computer_hand:
        print('あいこ')
    elif(player_hand=='グー'and computer_hand=='チョキ')or(player_hand=='チョキ'and computer_hand=='パー')or(player_hand=='パー'and computer_hand=='グー'):
        print('「あなたの勝ち！相手に1ダメージ！」')
        computer_hp=computer_hp-1
    else:
        print('「くそっ！あなたに1ダメージ！」')
        player_hp=player_hp-1

if player_hp>0:
    print('\nーーーーーーーあなたの完全勝利だ🏆ーーーーーーー')
else:
    print('\nあなたの体力が尽きた、、、ゲームオーバー💀')