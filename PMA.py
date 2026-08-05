from pickle import load
import time
import datetime
import pygame

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}. waiting for the alarm time...")
    sound_file = r"C:\Users\Mehrad\Desktop\Python\p-advanced\incoming_call_wakanda.mp3"
    is_running = True
    while is_running:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print(now)
        if now == alarm_time:
            print("Wake up! its time")
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.set_volume(1.0)
            pygame.mixer.music.play(loops = -1)
            print("is playing:", pygame.mixer.music.get_busy())
            is_running = False
        else:
            time.sleep(1)

    time.sleep(5)  # give it time to actually be heard before anything else happens
    input("Alarm ringing! Press Enter to stop it.")
    pygame.mixer.music.stop()








if __name__ == "__main__":
    alarm_time = input("Enter the alarm time in HH:MM:SS format: ")
    set_alarm(alarm_time)



