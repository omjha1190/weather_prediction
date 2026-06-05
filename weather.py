from tkinter import *
from tkinter import messagebox
import requests

root = Tk()
root.title("Weather App")
root.geometry("400x500")
root.config(bg="#87CEEB")

# ---------------- API KEY ----------------
API_KEY = "7577013b3b652f8dfbccd1835f9536a8"

# ---------------- FUNCTION ----------------
def get_weather():
    city = city_entry.get()
    if city == "":
        messagebox.showerror("Error", "Please enter city name")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", "City not found")
            return

        # Weather Data
        temp = data["main"]["temp"]
        weather = data["weather"][0]["main"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        # Update Labels
        temp_label.config(text=f"{temp}°C")
        weather_label.config(text=weather)
        humidity_label.config(text=f"Humidity: {humidity}%")
        wind_label.config(text=f"Wind Speed: {wind} m/s")
    except:
        messagebox.showerror("Error", "Something went wrong")


title = Label(
    root,
    text="Weather App",
    font=("Arial", 24, "bold"),
    bg="#87CEEB",
    fg="white"
)
title.pack(pady=20)

city_entry = Entry(
    root,
    font=("Arial", 16),
    width=20,
    justify="center"
)
city_entry.pack(pady=10)

search_btn = Button(
    root,
    text="Search Weather",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    padx=10,
    pady=5,
    command=get_weather
)
search_btn.pack(pady=10)

temp_label = Label(
    root,
    text="--°C",
    font=("Arial", 40, "bold"),
    bg="#87CEEB",
    fg="white"
)
temp_label.pack(pady=20)

weather_label = Label(
    root,
    text="Weather",
    font=("Arial", 20),
    bg="#87CEEB",
    fg="white"
)
weather_label.pack()

humidity_label = Label(
    root,
    text="Humidity",
    font=("Arial", 14),
    bg="#87CEEB",
    fg="white"
)
humidity_label.pack(pady=10)

wind_label = Label(
    root,
    text="Wind Speed",
    font=("Arial", 14),
    bg="#87CEEB",
    fg="white"
)
wind_label.pack()

root.mainloop()