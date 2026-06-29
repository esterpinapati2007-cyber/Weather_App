import tkinter as tk
import requests

# ---------------- API KEY ----------------
api_key = "a889159ab86438fab48c13c00b167c8a"

# ---------------- GET WEATHER FUNCTION ----------------
def get_weather():

    city = city_entry.get()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if str(data["cod"]) == "200":

        weather = data["weather"][0]["main"]

        if weather == "Clouds":
            icon.config(text="☁️")
        elif weather == "Rain":
            icon.config(text="🌧️")
        elif weather == "Clear":
            icon.config(text="☀️")
        elif weather == "Thunderstorm":
            icon.config(text="⛈️")
        else:
            icon.config(text="🌤")

        result.config(
            text=f"""City : {data['name']}

Temperature : {data['main']['temp']} °C

Feels Like : {data['main']['feels_like']} °C

Humidity : {data['main']['humidity']} %

Pressure : {data['main']['pressure']} hPa

Weather : {data['weather'][0]['description']}

Wind Speed : {data['wind']['speed']} m/s
"""
        )

    else:
        icon.config(text="❌")
        result.config(text="City not found")


# ---------------- CLEAR FUNCTION ----------------
def clear():
    city_entry.delete(0, tk.END)
    result.config(text="")
    icon.config(text="🌤")


# ---------------- WINDOW ----------------
window = tk.Tk()

window.title("Weather App")
window.geometry("600x700")
window.configure(bg="#D6F5FF")


# ---------------- TITLE ----------------
title = tk.Label(
    window,
    text="WEATHER APP",
    font=("Arial",22,"bold"),
    bg="#D6F5FF"
)
title.pack(pady=15)


# ---------------- ICON ----------------
icon = tk.Label(
    window,
    text="🌤",
    font=("Arial", 40),
    bg="#D6F5FF"
)

icon.pack()


# ---------------- CITY LABEL ----------------
city_label = tk.Label(
    window,
    text="Enter City",
    font=("Arial", 15),
    bg="#D6F5FF"
)

city_label.pack()


# ---------------- ENTRY ----------------
city_entry = tk.Entry(
    window,
    font=("Arial", 15),
    width=25
)

city_entry.pack(pady=10)


# ---------------- GET WEATHER BUTTON ----------------
button = tk.Button(
    window,
    text="Get Weather",
    font=("Arial", 12),
    command=get_weather
)

button.pack(pady=15)


# ---------------- RESULT BOX ----------------
result = tk.Label(
    window,
    text="",
    font=("Calibri", 14),
    bg="white",
    fg="black",
    width=35,
    height=10,
    justify="left",
    anchor="nw",
    relief="solid",
    padx=10,
    pady=10
)

result.pack()


# ---------------- CLEAR BUTTON ----------------
clear_button = tk.Button(
    window,
    text="Clear",
    font=("Arial", 12),
    command=clear
)

clear_button.pack(pady=10)


# ---------------- MAIN LOOP ----------------
window.mainloop()