import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
import os
import time

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

translate_db = {
    "кот": "cat", "собака": "dog", "яблоко": "apple", "молоко": "milk", "солнце": "sun",
    "банан": "banana", "школа": "school", "друг": "friend", "окно": "window", "жёлтый": "yellow",
    "технология": "technology", "университет": "university", "информация": "information", 
    "произношение": "pronunciation", "воображение": "imagination"
}

def start_game():
    recognizer = sr.Recognizer()
    score = 0
    lives = 3
    
    print("=== VOICE TRANSLATOR ===")
    level = input("Выбери уровень (easy/medium/hard): ").lower()
    
    words = words_by_level.get(level, words_by_level["easy"]).copy()
    random.shuffle(words)

    for word_ru in words:
        if lives <= 0:
            break

        print(f"\nСлово: ⭐ {word_ru.upper()}")
        print(f"Жизни: {'❤️' * lives} | Очки: {score}")
        input("Нажми Enter, когда будешь готов говорить")
        
        print("Запись...")
        fs = 44100
        duration = 3 
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()
        wav.write('temp.wav', fs, recording)

        try:
            with sr.AudioFile('temp.wav') as source:
                audio = recognizer.record(source)
                user_answer = recognizer.recognize_google(audio, language="en-US").lower()
                print(f"Ты сказал: {user_answer}")

                if user_answer == translate_db[word_ru]:
                    print("Верно!")
                    score += 10
                else:
                    print(f"НЕТ! Правильно: {translate_db[word_ru]}")
                    lives -= 1
        except:
            print("Не разобрал звук, говори громче и ближе к микрофону")
            lives -= 1

    print(f"\nКонец игры! Твой счет: {score}")

start_game()