
import random

# ============================================================
# JAPANESE VERB TRAINER
# Version: 2.0.0
# ============================================================

# VERB DATA
# Format: Japanese, Reading, Meanings

GROUP_1 = [
    ("会う", "あう", ["to meet"]),
    ("開く", "あく", ["to open"]),
    ("遊ぶ", "あそぶ", ["to play"]),
    ("洗う", "あらう", ["to wash"]),
    ("ある", "ある", ["to exist", "to be"]),
    ("歩く", "あるく", ["to walk"]),
    ("言う", "いう", ["to say"]),
    ("行く", "いく", ["to go"]),
    ("要る", "いる", ["to need"]),
    ("売る", "うる", ["to sell"]),
    ("置く", "おく", ["to put", "to place"]),
    ("押す", "おす", ["to push", "to press"]),
    ("泳ぐ", "およぐ", ["to swim"]),
    ("終わる", "おわる", ["to finish", "to end"]),
    ("買う", "かう", ["to buy"]),
    ("返す", "かえす", ["to return something"]),
    ("帰る", "かえる", ["to return", "to go home"]),
    ("掛かる", "かかる", ["to take time", "to cost"]),
    ("書く", "かく", ["to write"]),
    ("貸す", "かす", ["to lend"]),
    ("聞く", "きく", ["to listen", "to hear", "to ask"]),
    ("切る", "きる", ["to cut"]),
    ("知る", "しる", ["to know"]),
    ("吸う", "すう", ["to smoke", "to inhale"]),
    ("住む", "すむ", ["to live", "to reside"]),
    ("座る", "すわる", ["to sit"]),
    ("立つ", "たつ", ["to stand"]),
    ("頼む", "たのむ", ["to ask", "to request"]),
    ("違う", "ちがう", ["to differ", "to be different"]),
    ("使う", "つかう", ["to use"]),
    ("着く", "つく", ["to arrive"]),
    ("作る", "つくる", ["to make"]),
    ("出す", "だす", ["to take out", "to submit"]),
    ("止まる", "とまる", ["to stop"]),
    ("飛ぶ", "とぶ", ["to fly", "to jump"]),
    ("取る", "とる", ["to take", "to pick up"]),
    ("撮る", "とる", ["to take a photograph"]),
    ("鳴く", "なく", ["to make an animal sound"]),
    ("無くす", "なくす", ["to lose something"]),
    ("並ぶ", "ならぶ", ["to line up"]),
    ("習う", "ならう", ["to learn"]),
    ("登る", "のぼる", ["to climb"]),
    ("飲む", "のむ", ["to drink"]),
    ("乗る", "のる", ["to ride", "to get on"]),
    ("脱ぐ", "ぬぐ", ["to take off clothes"]),
    ("働く", "はたらく", ["to work"]),
    ("履く", "はく", ["to wear shoes", "to wear trousers"]),
    ("始まる", "はじまる", ["to begin"]),
    ("走る", "はしる", ["to run"]),
    ("話す", "はなす", ["to speak", "to talk"]),
    ("貼る", "はる", ["to stick", "to paste"]),
    ("引く", "ひく", ["to pull"]),
    ("弾く", "ひく", ["to play a musical instrument"]),
    ("吹く", "ふく", ["to blow"]),
    ("降る", "ふる", ["to fall", "to rain", "to snow"]),
    ("待つ", "まつ", ["to wait"]),
    ("曲がる", "まがる", ["to turn", "to bend"]),
    ("磨く", "みがく", ["to polish", "to brush teeth"]),
    ("持つ", "もつ", ["to hold", "to have"]),
    ("休む", "やすむ", ["to rest", "to take a day off"]),
    ("やる", "やる", ["to do", "to give"]),
    ("呼ぶ", "よぶ", ["to call", "to invite"]),
    ("読む", "よむ", ["to read"]),
    ("分かる", "わかる", ["to understand"]),
    ("渡す", "わたす", ["to hand over"]),
    ("渡る", "わたる", ["to cross"]),
    ("急ぐ", "いそぐ", ["to hurry"]),
    ("起こす", "おこす", ["to wake someone up"]),
    ("消す", "けす", ["to erase", "to turn off"]),
    ("閉まる", "しまる", ["to close"]),
    ("差す", "さす", ["to hold up an umbrella"]),
    ("起こす", "おこす", ["to wake someone up"]),
]

GROUP_2 = [
    ("開ける", "あける", ["to open"]),
    ("上げる", "あげる", ["to give", "to raise"]),
    ("浴びる", "あびる", ["to bathe", "to shower"]),
    ("入れる", "いれる", ["to put in"]),
    ("生まれる", "うまれる", ["to be born"]),
    ("起きる", "おきる", ["to wake up", "to get up"]),
    ("教える", "おしえる", ["to teach", "to tell"]),
    ("覚える", "おぼえる", ["to memorize", "to remember"]),
    ("降りる", "おりる", ["to get off"]),
    ("掛ける", "かける", ["to make a phone call", "to hang"]),
    ("借りる", "かりる", ["to borrow"]),
    ("消える", "きえる", ["to disappear", "to go out"]),
    ("着る", "きる", ["to wear upper-body clothing"]),
    ("答える", "こたえる", ["to answer"]),
    ("閉める", "しめる", ["to close", "to shut"]),
    ("締める", "しめる", ["to fasten", "to tighten"]),
    ("疲れる", "つかれる", ["to get tired"]),
    ("勤める", "つとめる", ["to work for a company"]),
    ("出かける", "でかける", ["to go out"]),
    ("出る", "でる", ["to leave", "to exit"]),
    ("寝る", "ねる", ["to sleep", "to go to bed"]),
    ("並べる", "ならべる", ["to arrange"]),
    ("晴れる", "はれる", ["to become sunny"]),
    ("見る", "みる", ["to see", "to watch"]),
    ("見せる", "みせる", ["to show"]),
    ("忘れる", "わすれる", ["to forget"]),
    ("始める", "はじめる", ["to begin", "to start"]),
]

GROUP_3 = [
    ("する", "する", ["to do"]),
    ("来る", "くる", ["to come"]),
    ("掃除する", "そうじする", ["to clean"]),
    ("散歩する", "さんぽする", ["to take a walk"]),
    ("勉強する", "べんきょうする", ["to study"]),
    ("結婚する", "けっこんする", ["to get married"]),
    ("電話する", "でんわする", ["to telephone", "to call"]),
    ("料理する", "りょうりする", ["to cook"]),
    ("練習する", "れんしゅうする", ["to practice"]),
    ("質問する", "しつもんする", ["to ask a question"]),
]

verbs = []

for group_number, group_data in [
    (1, GROUP_1),
    (2, GROUP_2),
    (3, GROUP_3)
]:
    for japanese, reading, meanings in group_data:
        verbs.append({
            "japanese": japanese,
            "reading": reading,
            "meaning": meanings,
            "group": group_number
        })

def to_te_form(reading, group):

    if group == 3:
        if reading.endswith("する"):
            return reading[:-2] + "して"

        elif reading == "くる":
            return "きて"

    elif group == 2:
        if reading.endswith("る"):
            return reading[:-1] + "て"

    elif group == 1:

        if reading == "いく":
            return "いって"

        ending = reading[-1]
        stem = reading[:-1]

        rules = {
            "う": "って",
            "つ": "って",
            "る": "って",
            "む": "んで",
            "ぶ": "んで",
            "ぬ": "んで",
            "く": "いて",
            "ぐ": "いで",
            "す": "して"
        }

        if ending in rules:
            return stem + rules[ending]

    raise ValueError(
        f"Cannot conjugate: {reading} (Group {group})"
    )

def show_header(title):

    print("\n" + "=" * 48)
    print(f"{title:^48}")
    print("=" * 48)


def show_verbs():

    show_header("JAPANESE VERB DICTIONARY")

    for index, verb in enumerate(verbs, start=1):

        print(
            f"{index:03}. "
            f"{verb['japanese']} "
            f"({verb['reading']}) "
            f"- {verb['meaning'][0]} "
            f"[Group {verb['group']}]"
        )

    print(f"\nTotal verbs: {len(verbs)}")


def search_verb():

    show_header("SEARCH VERB")

    query = input("Enter Japanese verb or reading: ").strip()

    results = [
        verb for verb in verbs
        if query in verb["japanese"]
        or query in verb["reading"]
    ]

    if not results:
        print("No matching verbs found.")
        return

    for verb in results:
        print(f"\nJapanese: {verb['japanese']}")
        print(f"Reading: {verb['reading']}")
        print(f"Meaning: {', '.join(verb['meaning'])}")
        print(f"Verb Group: {verb['group']}")

def show_results(score, attempts):

    show_header("QUIZ RESULTS")

    accuracy = (
        (score / attempts) * 100
        if attempts > 0 else 0
    )

    print(f"Correct answers : {score}")
    print(f"Wrong answers   : {attempts - score}")
    print(f"Total questions : {attempts}")
    print(f"Accuracy        : {accuracy:.1f}%")

    if accuracy == 100 and attempts > 0:
        print("\nPerfect accuracy.")
    elif accuracy >= 80:
        print("\nGood performance. Keep revising.")
    elif accuracy >= 50:
        print("\nYou need more revision.")
    else:
        print("\nYour fundamentals need work.")

def vocabulary_quiz():

    show_header("VOCABULARY QUIZ")

    score = 0
    attempts = 0

    while True:

        verb = random.choice(verbs)

        print(f"\nJapanese : {verb['japanese']}")
        print(f"Reading  : {verb['reading']}")

        answer = input(
            "\nMeaning (q to quit): "
        ).strip().lower()

        if answer == "q":
            break

        attempts += 1

        accepted_answers = [
            meaning.lower()
            for meaning in verb["meaning"]
        ]

        if answer in accepted_answers:

            score += 1
            print("Correct!")

        else:

            print("Incorrect!")
            print(
                "Accepted answers:",
                ", ".join(verb["meaning"])
            )

        print(f"Score: {score}/{attempts}")

    show_results(score, attempts)

def te_form_quiz():

    show_header("TE-FORM QUIZ")

    score = 0
    attempts = 0

    while True:

        verb = random.choice(verbs)

        print(f"\nJapanese : {verb['japanese']}")
        print(f"Reading  : {verb['reading']}")
        print(f"Group    : {verb['group']}")

        answer = input(
            "\nTe-form in hiragana (q to quit): "
        ).strip()

        if answer.lower() == "q":
            break

        attempts += 1

        correct_answer = to_te_form(
            verb["reading"],
            verb["group"]
        )

        if answer == correct_answer:

            score += 1
            print("Correct!")

        else:

            print("Incorrect!")
            print(f"Correct answer: {correct_answer}")

        print(f"Score: {score}/{attempts}")

    show_results(score, attempts)

def quiz_menu():

    while True:

        show_header("QUIZ MENU")

        print("1. Vocabulary Quiz")
        print("2. Te-form Quiz")
        print("3. Back to Main Menu")

        choice = input("\nChoose: ").strip()

        if choice == "1":
            vocabulary_quiz()

        elif choice == "2":
            te_form_quiz()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Try again.")

def main():

    while True:

        show_header("JAPANESE VERB TRAINER")

        print("1. Show All Verbs")
        print("2. Search Verb")
        print("3. Quiz")
        print("4. Exit")

        choice = input("\nChoose: ").strip()

        if choice == "1":
            show_verbs()

        elif choice == "2":
            search_verb()

        elif choice == "3":
            quiz_menu()

        elif choice == "4":
            print("\nThank you for studying Japanese!")
            break

        else:
            print("\nInvalid choice. Enter 1-4.")

if __name__ == "__main__":
    main()