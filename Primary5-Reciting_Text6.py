import pygame
import sys
import random
import threading
import time
import re
import math
from datetime import datetime
from difflib import SequenceMatcher

try:
    import speech_recognition as sr
    VOICE_AVAILABLE = True
    running = True
    while running:
        for event in pygame.event():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_l:
                    # 语言切换：L 键循环切换语言
                    languages = ['zh_CN', 'zh_TW', 'en_US', 'ja_JP']
                    current_lang_index = languages.index(current_language)
                    current_language = languages[(current_lang_index + 1) % len(languages)]
                    message = get_text('language') + ': ' + current_language
                elif event.key == pygame.K_F11:
                    is_fullscreen = not is_fullscreen
                    if is_fullscreen:
                        screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((WIDTH, HEIGHT))
                elif event.key == pygame.K_v:
                    if VOICE_AVAILABLE and not voice_listening:
                        started = start_listening()
                        if not started:
                            message = "語音識別不可用，請安裝 speech_recognition 與 PyAudio。"
                    else:
                        message = "語音識別不可用或正在聆聽中。"
                elif event.key == pygame.K_s:
                    shop_open = not shop_open
                elif event.key == pygame.K_1:
                    if shop_open:
                        buy_item('1')
                    else:
                        use_item('1')
                elif event.key == pygame.K_2:
                    if shop_open:
                        buy_item('2')
                    else:
                        use_item('2')
                elif event.key == pygame.K_3:
                    if shop_open:
                        buy_item('3')
                    else:
                        use_item('3')
                elif event.key == pygame.K_BACKSPACE:
                    typed_text = typed_text[:-1]
                elif event.key == pygame.K_RETURN:
                    check_answer()
                else:
                    # 只拼接可打印字符
                    if hasattr(event, 'unicode') and event.unicode:
                        typed_text += event.unicode

        screen.fill((20, 30, 70))
        elif event.key == pygame.K_v:
                        if VOICE_AVAILABLE and not voice_listening:
                            started = start_listening()
                            if not started:
                                message = "語音識別不可用，請安裝 speech_recognition 與 PyAudio。"
                        else:
                            message = "語音識別不可用或正在聆聽中。"
                    elif event.key == pygame.K_s:
                        shop_open = not shop_open
                    elif event.key == pygame.K_1:
                        if shop_open:
                            buy_item('1')
                        else:
                            use_item('1')
                    elif event.key == pygame.K_2:
                        if shop_open:
                            buy_item('2')
                        else:
                            use_item('2')
                    elif event.key == pygame.K_3:
                        if shop_open:
                            buy_item('3')
                        else:
                            use_item('3')
                    elif event.key == pygame.K_BACKSPACE:
                        typed_text = typed_text[:-1]
                    elif event.key == pygame.K_RETURN:
                        check_answer()
                    else:
                        # 只拼接可打印字符
                        if hasattr(event, 'unicode') and event.unicode:
                            typed_text += event.unicode
    },
    'en_US': {
        'title': 'Recite Ocean Park',
        'sentence': 'Sentence',
        'stage_show': 'Show Original',
        'stage_hide': 'Hide Original',
        'current_sentence': 'Current Sentence:',
        'your_input': 'Your Input:',
        'hint': 'Press Enter to submit. Press Backspace to edit. Press V for voice input. Press 1/2/3 for items, S for shop.',
        'coins': 'Coins',
        'items': 'Items',
        'show_original': 'Show Original',
        'reveal_first': 'Reveal First Words',
        'coin_boost': 'Coin Booster',
        'shop_title': 'Shop',
        'shop_items': ['Show Original (once): 20 Coins', 'Reveal First Words (once): 5 Coins', 'Coin Booster (permanent): 50 Coins'],
        'shop_close': 'Press S to close shop.',
        'listening': 'Listening...',
        'first_round': 'Round 1',
        'second_round': 'Round 2',
        'correct': 'Correct',
        'incorrect': 'Incorrect',
        'get_coins': 'Get',
        'text_hidden': '(Original text hidden, please write from memory)',
        'no_detection': 'No input detected. Please try again.',
        'language': 'Language'
    },
    'ja_JP': {
        'title': 'オーシャンパーク暗誦',
        'sentence': '文',
        'stage_show': '原文表示',
        'stage_hide': '原文非表示',
        'current_sentence': '現在の文：',
        'your_input': 'あなたの入力：',
        'hint': 'Enter キーで送信。Backspace キーで編集。V キーで音声入力。1/2/3 キーでアイテム使用、S キーでショップ。',
        'coins': 'コイン',
        'items': 'アイテム',
        'show_original': '原文表示',
        'reveal_first': '最初の文字を表示',
        'coin_boost': 'コイン増幅器',
        'shop_title': 'ショップ',
        'shop_items': ['原文表示（1回）: 20 コイン', '最初の文字を表示（1回）: 5 コイン', 'コイン増幅器（永久）: 50 コイン'],
        'shop_close': 'S キーでショップを閉じます。',
        'listening': '聴いています...',
        'first_round': 'ラウンド 1',
        'second_round': 'ラウンド 2',
        'correct': '正解',
        'incorrect': '不正解',
        'get_coins': '獲得',
        'text_hidden': '（原文は非表示です。記憶から書いてください）',
        'no_detection': '入力が検出されませんでした。もう一度お試しください。',
        'language': '言語'
    }
}

# 当前语言
current_language = 'zh_CN'

def get_text(key):
    """获取当前语言的文本"""
    return LANGUAGES.get(current_language, LANGUAGES['zh_CN']).get(key, key)

passage = [
    "A trip to Ocean Park is always a lot of fun.",
    "You can ride on the cable cars and see the great views.",
    "You can visit the aquarium and watch the fish there.",
    "Everyone enjoys seeing the dolphins perform tricks at the Dolphin Show.",
    "Seeing the pandas is wonderful as they are so cute.",
    "There are many fun rides to go on and other things to do and see.",
    "You will enjoy your trip to Ocean Park."
]

# 游戏状态
current_index = random.randrange(len(passage))
attempt_stage = 0  # 0: 首次显示原文；1: 第二次隐藏原文
seen_counts = [0] * len(passage)

typed_text = ""
message = get_text('hint')

coins = 0
coin_multiplier = 1
inventory = {"show_original": 0, "reveal_first": 0, "coin_boost": 0}

show_original_override = False
reveal_first_used = False
voice_listening = False
shop_open = False


def normalize_text(s):
    if not s:
        return ""
    s = s.lower()
    # 去掉空白和标点，只保留字母、数字
    s = re.sub(r"[^\w]", "", s)
    return s


def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def choose_new_sentence():
    global current_index
    if len(passage) <= 1:
        return
    new_idx = current_index
    tries = 0
    while new_idx == current_index and tries < 10:
        new_idx = random.randrange(len(passage))
        tries += 1
    current_index = new_idx


def listen_in_thread():
    global typed_text, message, voice_listening
    voice_listening = True
    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.5)
            message = "正在聆聽，請開始說話..."
            audio = r.listen(source, timeout=6, phrase_time_limit=8)
        result = r.recognize_google(audio, language='zh-CN')
        typed_text = result
        message = "語音識別結果：" + typed_text
    except Exception as e:
        message = "語音識別失敗：" + str(e)
    voice_listening = False


def start_listening():
    if not VOICE_AVAILABLE:
        return False
    t = threading.Thread(target=listen_in_thread, daemon=True)
    t.start()
    return True


def check_answer():
    global typed_text, attempt_stage, coins, message, show_original_override, reveal_first_used
    user = normalize_text(typed_text)
    correct = normalize_text(passage[current_index])
    if not user:
        message = get_text('no_detection')
        return

    score = similarity(user, correct)
    is_correct = score >= 0.6

    if attempt_stage == 0:
        # 第一次显示原文后，无论对错都进入第二轮（隐藏原文）
        if is_correct:
            reward = 2 * coin_multiplier
            coins += reward
            message = f"{get_text('first_round')}：{get_text('correct')}！{get_text('get_coins')} {reward} {get_text('coins')}。"
        else:
            message = f"{get_text('first_round')}：已提交，進入{get_text('second_round')}。"
        attempt_stage = 1
        show_original_override = False
        reveal_first_used = False
        typed_text = ""
    else:
        # 第二輪：隱藏原文，答對獎勵更高
        if is_correct:
            reward = 10 * coin_multiplier
            coins += reward
            message = f"{get_text('second_round')}：{get_text('correct')}！{get_text('get_coins')} {reward} {get_text('coins')}。"
        else:
            message = f"{get_text('second_round')}：{get_text('incorrect')}。"
        # 下一句
        choose_new_sentence()
        attempt_stage = 0
        typed_text = ""


def use_item(key):
    global show_original_override, reveal_first_used, coin_multiplier, message
    if key == '1':
        if inventory['show_original'] > 0:
            inventory['show_original'] -= 1
            show_original_override = True
            message = "已使用：" + get_text('show_original') + "。"
        else:
            message = "沒有該道具，按 S 打開商店購買。"
    elif key == '2':
        if inventory['reveal_first'] > 0:
            inventory['reveal_first'] -= 1
            reveal_first_used = True
            message = "已使用：" + get_text('reveal_first') + "。"
        else:
            message = "沒有該道具，按 S 打開商店購買。"
    elif key == '3':
        if inventory['coin_boost'] > 0:
            inventory['coin_boost'] -= 1
            coin_multiplier += 1
            message = "已使用：" + get_text('coin_boost') + "。"
        else:
            message = "沒有該道具，按 S 打開商店購買。"


def buy_item(key):
    global coins, message
    costs = {'1': 20, '2': 5, '3': 50}
    items = {'1': 'show_original', '2': 'reveal_first', '3': 'coin_boost'}
    cost = costs.get(key)
    item = items.get(key)
    if cost is None or item is None:
        return
    if coins >= cost:
        coins -= cost
        inventory[item] += 1
        message = "購買成功：" + items[key] + " x1。"
    else:
        message = get_text('coins') + "不足，無法購買。"


def wrap_text(text, x, y, max_width, font_obj, color=(255, 255, 255)):
    # 支援中文逐字換行
    cur = ''
    for ch in text:
        test = cur + ch
        surface = font_obj.render(test, True, color)
        if surface.get_width() > max_width:
            if cur:
                screen.blit(font_obj.render(cur, True, color), (x, y))
                y += font_obj.get_height() + 5
            cur = ch
        else:
            cur = test
    if cur:
        screen.blit(font_obj.render(cur, True, color), (x, y))
        y += font_obj.get_height() + 5
    return y


def main():
    global current_index, attempt_stage, typed_text, message, coins, coin_multiplier
    global inventory, show_original_override, reveal_first_used, voice_listening, shop_open
    global is_fullscreen, screen, current_language
    
    running = True
    while running:
        for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l:
                # 语言切换：L 键循环切换语言
                languages = ['zh_CN', 'zh_TW', 'en_US', 'ja_JP']
                current_lang_index = languages.index(current_language)
                current_language = languages[(current_lang_index + 1) % len(languages)]
                message = get_text('language') + ': ' + current_language
            elif event.key == pygame.K_F11:
                is_fullscreen = not is_fullscreen
                if is_fullscreen:
                    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
                else:
                    screen = pygame.display.set_mode((WIDTH, HEIGHT))
            elif event.key == pygame.K_v:
                if VOICE_AVAILABLE and not voice_listening:
                    started = start_listening()
                    if not started:
                        message = "語音識別不可用，請安裝 speech_recognition 與 PyAudio。"
                else:
                    message = "語音識別不可用或正在聆聽中。"
            elif event.key == pygame.K_s:
                shop_open = not shop_open
            elif event.key == pygame.K_1:
                if shop_open:
                    buy_item('1')
                else:
                    use_item('1')
            elif event.key == pygame.K_2:
                if shop_open:
                    buy_item('2')
                else:
                    use_item('2')
            elif event.key == pygame.K_3:
                if shop_open:
                    buy_item('3')
                else:
                    use_item('3')
            elif event.key == pygame.K_BACKSPACE:
                typed_text = typed_text[:-1]
            elif event.key == pygame.K_RETURN:
                check_answer()
            else:
                # 只拼接可打印字符
                if hasattr(event, 'unicode') and event.unicode:
                    typed_text += event.unicode

    screen.fill((20, 30, 70))

    # 標題與狀態
    draw_title = big_font.render(get_text('title'), True, (255, 220, 100))
    screen.blit(draw_title, (20, 20))
    stage_text = get_text('stage_show') if attempt_stage == 0 else get_text('stage_hide')
    status = font.render(f"{get_text('sentence')} {current_index + 1} / {len(passage)}    {get_text('language')}: {current_language}", True, (200, 220, 255))
    screen.blit(status, (20, 80))

    # 顯示句子或隱藏
    y_text = 120
    if attempt_stage == 0 or show_original_override:
        y_text = wrap_text(passage[current_index], 20, y_text, 640, font, (180, 255, 180))
    else:
        if reveal_first_used:
            # 顯示前兩個字
            first_chars = passage[current_index][:2]
            masked = first_chars + ' ' + '□' * max(1, len(passage[current_index]) - 2)
            y_text = wrap_text(masked, 20, y_text, 640, font, (200, 200, 200))
        else:
            y_text = wrap_text(get_text('text_hidden'), 20, y_text, 640, font, (200, 200, 200))

    # 輸入框
    screen.blit(font.render(get_text('your_input'), True, (220, 220, 220)), (20, 240))
    screen.blit(font.render(typed_text, True, (255, 255, 255)), (20, 270))

    # 提示與訊息
    screen.blit(font.render(message, True, (255, 200, 200)), (20, 320))
    screen.blit(font.render(get_text('hint') + " 按 L 切换语言。", True, (200, 200, 220)), (20, 360))

    # 幣和道具欄
    screen.blit(font.render(f"{get_text('coins')}: {coins}", True, (255, 215, 0)), (700, 20))
    inv_y = 60
    screen.blit(font.render(get_text('items') + ":", True, (200, 255, 255)), (700, inv_y))
    inv_y += 30
    screen.blit(font.render(f"1 {get_text('show_original')} x{inventory['show_original']}", True, (220, 220, 220)), (700, inv_y))
    inv_y += 26
    screen.blit(font.render(f"2 {get_text('reveal_first')} x{inventory['reveal_first']}", True, (220, 220, 220)), (700, inv_y))
    inv_y += 26
    screen.blit(font.render(f"3 {get_text('coin_boost')} x{inventory['coin_boost']}", True, (220, 220, 220)), (700, inv_y))

    # 商店介面
    if shop_open:
        overlay = pygame.Surface((WIDTH - 100, HEIGHT - 100))
        overlay.set_alpha(230)
        overlay.fill((40, 40, 60))
        screen.blit(overlay, (50, 50))
        shop_title = big_font.render(get_text('shop_title'), True, (255, 255, 255))
        screen.blit(shop_title, (80, 80))
        shop_items = LANGUAGES.get(current_language, LANGUAGES['zh_CN']).get('shop_items', [])
        screen.blit(font.render("1 - " + shop_items[0], True, (200, 200, 200)), (80, 150))
        screen.blit(font.render("2 - " + shop_items[1], True, (200, 200, 200)), (80, 180))
        screen.blit(font.render("3 - " + shop_items[2], True, (200, 200, 200)), (80, 210))
        screen.blit(font.render(get_text('shop_close'), True, (200, 200, 200)), (80, 260))

    if voice_listening:
        screen.blit(font.render(get_text('listening'), True, (100, 255, 100)), (20, 400))

    pygame.display.flip()
    clock.tick(30)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
