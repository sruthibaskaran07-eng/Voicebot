from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import speech_recognition as sr
from time import sleep

# Voice input
r = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak something...")
    audio = r.listen(source)

try:
    query = r.recognize_google(audio)
    print("You said:", query)
except:
    print("Sorry, I couldn't hear you.")
    query = ""

# Selenium browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.google.com")
sleep(2)

if query != "":
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys(query)
    search_box.submit()

# --------------- KEEP BROWSER OPEN ---------------
input("Press Enter to close browser...")
driver.quit()

