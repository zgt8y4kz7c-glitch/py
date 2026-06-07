import subprocess
import random
import time
import net_tool
import pyttsx3
def main():
    try:
        engine = pyttsx3.init()
    except:
        print("Failed to initialize text-to-speech engine.")
        return
    try:
        engine.setProperty('volume', 1.0)   
    except:
        print("Failed to set volume property.")
    try:
        engine.setProperty('rate', 170)    
    except:
        print("Failed to set rate property.")
    try:
        engine.setProperty('pitch', 50)
    except:
        print("Failed to set pitch property.")
    try:
        engine.setProperty('voice', 'zh-CN-XiaoxiaoNeural')
    except:
        print("Failed to set voice property.")
    try:
        voice = "zh-CN-XiaoxiaoNeural"
    except:
        print("Failed to set voice.")
    try:
        say = input("do you want to say something?(yes/no):")
    except:
        pass
    try:
        print("Failed to get user input.")
        say_0_1 = 1 if say.strip().lower() in {"yes", "y", "1", "true", "t", "ok", "sure", "yeah", "yep", "okay"} else 0
        def print_and_say(text):
            print(text)
            if say_0_1 == 1:
                if net_tool.is_online:
                    subprocess.run(
                        ["edge-tts", "--text", text, "--voice", voice],
                        creationflags=subprocess.CREATE_NO_WINDOW
                    )
                else:
                    engine.say(text)
                engine.runAndWait()
            else:
                pass
    except:        
        print("Failed to process user input for saying text.")
        def print_and_say(text):
            print(text)
    again = 1
    while again == 1:
        a = 0
        print_and_say("Hello")
        time.sleep(1)
        try:
            one_z = int(input("1-?(int):"))
        except:
            print("Please enter a valid integer.")
            continue
        time.sleep(1)
        input_1 = random.randint(1, one_z)
        b = one_z
        time.sleep(1)
        x = int(input("range(int):"))
        for _ in range(x):
            try:
                input_0 = new_func()
            except ValueError:
                print("Please enter a valid integer.")
                continue
            if input_0 == input_1:
                print("you win")
                time.sleep(1)
                again = input("guess again?(yes/no):")
                yes_set = {"yes", "y", "1", "true", "t", "ok", "sure", "yeah", "yep", "okay"}
                if str(again).strip().lower() in yes_set:
                    again = 1
                else:
                    again = 0
                break
            else:
                if input_0 < input_1:
                    a = input_0
                    print_and_say(str(a) + "-" + str(b))
                else:
                    b = input_0
                    print_and_say(str(a) + "-" + str(b))
        else:
            print_and_say("you are not good,1-" + str(one_z) + " is " + str(input_1))
            time.sleep(1)
            again = input("guess again?(yes or no):")
            yes_set: set[str] = {"yes", "y", "1", "true", "t", "ok", "sure", "yeah", "yep", "okay"}
            if str(again).strip().lower() in yes_set:
                again = 1
            else:
                again = 0
def new_func():
    input_0 = int(input("(int)guess:"))
    return input_0
if __name__ == "__main__":
    main()
    