import customtkinter as ctk
import calendar
from datetime import datetime, timedelta
import sqlite3
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import messagebox, simpledialog


# ================= CTK SETUP =================
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

# ================= COLORS =================
BG = "#1e1e1e"
CARD = "#2a2a2a"
NORMAL_DAY = "#3a3a3a"
WEEKEND = "#695E5E"

PRESENT = "#4caf50"
ABSENT = "#e57373"
HOLIDAY = "#9c6ade"
OFFICIAL_HOLIDAY = "#00bfff"

LIGHT_GREY = "#cccccc"


# ================= DATABASE =================
conn = sqlite3.connect("attendance.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS attendance (date TEXT PRIMARY KEY, status TEXT)")
cur.execute("CREATE TABLE IF NOT EXISTS extra_holidays (date TEXT PRIMARY KEY, name TEXT)")
cur.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
conn.commit()

def save_attendance(date, status):
    cur.execute("REPLACE INTO attendance VALUES (?,?)", (date, status))
    conn.commit()

def get_all_attendance():
    cur.execute("SELECT * FROM attendance")
    return dict(cur.fetchall())

def save_extra_holiday(date, name):
    cur.execute("REPLACE INTO extra_holidays VALUES (?,?)", (date, name))
    conn.commit()

def get_extra_holidays():
    cur.execute("SELECT * FROM extra_holidays")
    return dict(cur.fetchall())

def save_setting(key, value):
    cur.execute("REPLACE INTO settings VALUES (?,?)", (key, value))
    conn.commit()

def get_setting(key, default=None):
    cur.execute("SELECT value FROM settings WHERE key=?", (key,))
    row = cur.fetchone()
    return row[0] if row else default

# ================= SRI LANKA OFFICIAL HOLIDAYS (sample) =================
holidays = {
 "2025-01-13": "Duruthu Full Moon Poya Day",
 "2025-01-14": "Tamil Thai Pongal Day",
 "2025-02-04": "Independence Day",
 "2025-02-12": "Navam Full Moon Poya Day",
 "2025-02-26": "Maha Shivaratri Day",
 "2025-03-13": "Madin Full Moon Poya Day",
 "2025-03-31": "Eid al-Fitr",
 "2025-04-12": "Bak Full Moon Poya Day",
 "2025-04-13": "Day Before Sinhala & Tamil New Year",
 "2025-04-14": "Sinhala & Tamil New Year Day",
 "2025-04-15": "Special Bank Holiday",
 "2025-04-18": "Good Friday",
 "2025-05-01": "May Day",
 "2025-05-12": "Vesak Full Moon Poya Day",
 "2025-05-13": "Day After Vesak",
 "2025-06-07": "Eid al-Adha (Hajj Festival)",
 "2025-06-10": "Poson Full Moon Poya Day",
 "2025-07-10": "Esala Full Moon Poya Day",
 "2025-08-08": "Nikini Full Moon Poya Day",
 "2025-09-05": "Milad-Un-Nabi",
 "2025-09-07": "Binara Full Moon Poya Day",
 "2025-10-06": "Vap Full Moon Poya Day",
 "2025-10-20": "Deepavali",
 "2025-11-05": "Il Full Moon Poya Day",
 "2025-12-04": "Unduvap Full Moon Poya Day",
 "2025-12-25": "Christmas Day",
 "2026-01-03": "Duruthu Full Moon Poya Day",
 "2026-01-15": "Tamil Thai Pongal Day",
 "2026-02-01": "Navam Full Moon Poya Day",
 "2026-02-04": "Independence Day",
 "2026-02-15": "Maha Shivaratri Day",
 "2026-03-02": "Medin Full Moon Poya Day",
 "2026-03-21": "Id‑ul‑Fitr (Ramazan Festival Day)",
 "2026-04-01": "Bak Full Moon Poya Day",
 "2026-04-03": "Good Friday",
 "2026-04-13": "Day Prior to Sinhala & Tamil New Year",
 "2026-04-14": "Sinhala & Tamil New Year Day",
 "2026-05-01": "Vesak Full Moon Poya Day / May Day",
 "2026-05-02": "Day Following Vesak Full Moon Poya Day",
 "2026-05-28": "Id‑ul‑Allah (Hadj Festival Day)",
 "2026-05-30": "Adhi Poson Full Moon Poya Day",
 "2026-06-29": "Poson Full Moon Poya Day",
 "2026-07-29": "Esala Full Moon Poya Day",
 "2026-08-26": "Milad‑Un‑Nabi (Prophet’s Birthday)",
 "2026-08-27": "Nikini Full Moon Poya Day",
 "2026-09-26": "Binara Full Moon Poya Day",
 "2026-10-25": "Vap Full Moon Poya Day",
 "2026-11-08": "Deepavali Festival Day",
 "2026-11-24": "Il Full Moon Poya Day",
 "2026-12-23": "Unduvap Full Moon Poya Day",
 "2026-12-25": "Christmas Day"
}

# ================= APP =================
root = ctk.CTk()
root.title("✨ Attendance Analyzer ✨")
root.geometry("1050x700")
root.minsize(850, 550)

day_font = ctk.CTkFont(size=14, weight="bold")
header_font = ctk.CTkFont(size=24, weight="bold")
day_buttons = {}
current_year = datetime.now().year
current_month = datetime.now().month

# ================= FONTS SCALING =================
def scale_fonts(e):
    w = root.winfo_width()
    size = max(12, min(18, w // 60))
    day_font.configure(size=size)
    header_font.configure(size=size + 6)

root.bind("<Configure>", scale_fonts)

# ================= TABS =================
tabs = ctk.CTkTabview(root, width=1050, height=700)
tabs.pack(expand=True, fill="both", padx=12, pady=12)
tabs.tab_height = 50  # bigger tab bar

calendar_tab = tabs.add("📅 Calendar")
analyzer_tab = tabs.add("📊 Attendance")
settings_tab = tabs.add("⚙ Settings")

# ================= CALENDAR HEADER =================
header = ctk.CTkFrame(calendar_tab, fg_color="transparent")
header.pack(fill="x", pady=10)
header.grid_columnconfigure((0,1,2,3), weight=1)

def prev_month():
    global current_month, current_year
    current_month -= 1
    if current_month < 1:
        current_month = 12
        current_year -= 1
    update_calendar()
    update_analyzer()

def next_month():
    global current_month, current_year
    current_month += 1
    if current_month > 12:
        current_month = 1
        current_year += 1
    update_calendar()
    update_analyzer()

def add_user_holiday():
    popup = ctk.CTkToplevel(root, fg_color="#2a2a2a")  # dark background
    popup.geometry("400x300")  # bigger size
    popup.title(" ➕ Add Holiday")
    popup.grab_set()

    ctk.CTkLabel(popup, text="Holiday Start Date (YYYY-MM-DD):", font=ctk.CTkFont(size=16)).pack(pady=8)
    start_entry = ctk.CTkEntry(popup, width=200)
    start_entry.pack(pady=4)

    ctk.CTkLabel(popup, text="Holiday End Date (YYYY-MM-DD):", font=ctk.CTkFont(size=16)).pack(pady=8)
    end_entry = ctk.CTkEntry(popup, width=200)
    end_entry.pack(pady=4)

    ctk.CTkLabel(popup, text="Holiday Name:", font=ctk.CTkFont(size=16)).pack(pady=8)
    name_entry = ctk.CTkEntry(popup, width=200)
    name_entry.pack(pady=4)

    def save():
        start_date_str = start_entry.get()
        end_date_str = end_entry.get()
        name = name_entry.get()
        if not start_date_str or not end_date_str or not name:
            return  # do nothing if any field is empty
        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
            end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
            if end_date < start_date:
                ctk.CTkLabel(popup, text="❌ End date cannot be before start date.", text_color="red").pack(pady=4)
                return
            for i in range((end_date - start_date).days + 1):
                day = start_date + timedelta(days=i)
                save_extra_holiday(day.strftime("%Y-%m-%d"), name)
            ctk.CTkLabel(popup, text=f"🎉 {name} marked as holiday!", text_color="#4caf50").pack(pady=8)
            update_calendar()
        except:
            ctk.CTkLabel(popup, text="❌ Invalid date format. Use YYYY-MM-DD.", text_color="red").pack(pady=4)

    ctk.CTkButton(popup, text="Save Holiday", fg_color="#466556", command=save).pack(pady=20)

button_font = ctk.CTkFont(size=18, weight="bold")
month_font = ctk.CTkFont(size=30, weight="bold")

ctk.CTkButton(header, text="⬅ Prev", command=prev_month,
               fg_color="transparent", border_width=2, font=button_font).grid(row=0, column=0, sticky="w", padx=10)
month_label = ctk.CTkLabel(header, font=month_font)
month_label.grid(row=0, column=1)
ctk.CTkButton(header, text="Next ➡", command=next_month,
               fg_color="transparent", border_width=2, font=button_font).grid(row=0, column=2, sticky="e", padx=10)
ctk.CTkButton(header, text="➕ Add Holiday", command=add_user_holiday,
               fg_color="#466556", font=button_font).grid(row=0, column=3, sticky="e", padx=10)

# ================= CALENDAR GRID =================
grid = ctk.CTkFrame(calendar_tab)
grid.pack(expand=True, fill="both", padx=8, pady=8)
for i in range(7): grid.grid_columnconfigure(i, weight=1)

day_name_font = ctk.CTkFont(size=18, weight="bold")  # bigger day names
day_button_font = ctk.CTkFont(size=14, weight="bold")  # smaller day blocks
for i, d in enumerate(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]):
    ctk.CTkLabel(grid, text=d, font=day_name_font).grid(row=0, column=i, pady=8)

# ================= MARK DAY =================
def mark_day(day):
    date_key = f"{current_year}-{current_month:02d}-{day:02d}"
    all_hols = {**holidays, **get_extra_holidays()}

    weekday = datetime.strptime(date_key, "%Y-%m-%d").weekday()  # 0=Mon, 6=Sun
    if weekday >= 5:
        messagebox.showinfo("Weekend Blocked", "Attendance marking is disabled for weekends!")
        return

    if date_key in holidays:
        messagebox.showinfo("Official Holiday 🇱🇰", f"{holidays[date_key]}\nAttendance marking is disabled.")
        return

    popup = ctk.CTkToplevel(root)
    popup.geometry("300x220")
    popup.grab_set()
    ctk.CTkLabel(popup, text=f"Mark attendance for {date_key}", font=day_font).pack(pady=8)
    if date_key in all_hols:
        ctk.CTkLabel(popup, text=f"Holiday: {all_hols[date_key]}", font=day_font, text_color="cyan").pack(pady=4)

    def save(status):
        save_attendance(date_key, status)
        update_calendar()
        update_analyzer()
        popup.destroy()

    def remove():
        cur.execute("DELETE FROM attendance WHERE date=?", (date_key,))
        conn.commit()
        update_calendar()
        update_analyzer()
        popup.destroy()

    ctk.CTkButton(popup, text="✅ Present", fg_color=PRESENT, command=lambda: save("Present")).pack(pady=4)
    ctk.CTkButton(popup, text="❌ Absent", fg_color=ABSENT, command=lambda: save("Absent")).pack(pady=4)
    ctk.CTkButton(popup, text="🎉 Holiday", fg_color=HOLIDAY, command=lambda: save("Holiday")).pack(pady=4)
    ctk.CTkButton(popup, text="🗑 Remove Status", fg_color="#9e9e9e", command=remove).pack(pady=8)

# ================= UPDATE CALENDAR =================
def update_calendar():
    month_label.configure(text=f"{calendar.month_name[current_month]} {current_year}")
    for b in day_buttons.values(): b.destroy()
    day_buttons.clear()
    data = get_all_attendance()
    extra = get_extra_holidays()
    cal_data = calendar.monthcalendar(current_year, current_month)
    for r, week in enumerate(cal_data, start=1):
        grid.grid_rowconfigure(r, weight=1)
        for c, day in enumerate(week):
            if day == 0: continue
            date_key = f"{current_year}-{current_month:02d}-{day:02d}"
            weekday = c
            if date_key in holidays:
                color = OFFICIAL_HOLIDAY
            elif date_key in extra:
                color = HOLIDAY
            elif date_key in data:
                color = PRESENT if data[date_key]=="Present" else ABSENT if data[date_key]=="Absent" else HOLIDAY
            else:
                color = WEEKEND if weekday >=5 else NORMAL_DAY
            btn = ctk.CTkButton(grid, text=str(day), fg_color=color, font=day_button_font,
                                 command=lambda d=day: mark_day(d))
            btn.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)
            day_buttons[date_key] = btn

update_calendar()

# ================= ANALYZER =================
ax_fig, ax_chart = None, None
def build_analyzer(tab):
    global ax_fig, ax_chart
    frame = ctk.CTkFrame(tab, fg_color=CARD, corner_radius=16)
    frame.pack(expand=True, fill="both", padx=20, pady=20)
    fig, ax = plt.subplots(figsize=(6,4))
    fig.patch.set_facecolor(CARD)
    ax.set_facecolor(CARD)
    canvas = FigureCanvasTkAgg(fig, frame)
    canvas.get_tk_widget().pack(expand=True, fill="both", padx=10, pady=10)
    ax_fig, ax_chart = fig, ax
    return ax, canvas

ax, canvas = build_analyzer(analyzer_tab)

summary_label = ctk.CTkLabel(analyzer_tab, text="", font=ctk.CTkFont(size=20), text_color="white")
summary_label.pack(pady=5)

def update_analyzer():
    data = get_all_attendance()
    extra = get_extra_holidays()
    present = 0
    absent = 0
    holiday = 0
    school_days = 0

    all_holidays = {**holidays, **extra}  # combine official + user holidays

    # only count days that are marked Present or Absent
    for date_str, status in data.items():
        if status not in ["Present", "Absent"]:
            continue  # ignore holidays in attendance
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        weekday = dt.weekday()
        if weekday < 5 and date_str not in holidays:
            # real school day (Mon-Fri, ignoring official holidays)
            school_days += 1
            if status == "Present":
                present += 1
            elif status == "Absent":
                absent += 1

    # separately count holidays for chart
    for date_str, status in data.items():
        if status == "Holiday" or date_str in holidays:
            holiday += 1

    percent = (present / school_days * 100) if school_days else 0

    ax.clear()
    ax.bar(["Present","Absent","Holiday"], [present, absent, holiday], color=[PRESENT, ABSENT, HOLIDAY])
    ax.set_title(f"Attendance: {percent:.1f}% (80% needed)", color='white', fontsize=16)
    ax.tick_params(colors="white")
    ax.set_facecolor(CARD)
    ax_fig.patch.set_facecolor(CARD)
    canvas.draw()

    summary_label.configure(text=f"You attended {present} days out of {school_days} school days.")

update_analyzer()

# ================= SETTINGS =================
ctk.CTkLabel(settings_tab, text="Appearance", font=header_font).pack(pady=20)
dark_mode = ctk.BooleanVar(value=(ctk.get_appearance_mode()=="Dark"))

def toggle_mode():
    ctk.set_appearance_mode("Light" if dark_mode.get() else "Dark")
    save_setting("theme", "dark" if dark_mode.get() else "light")

ctk.CTkCheckBox(settings_tab, text="🌙 Dark Mode", variable=dark_mode, command=toggle_mode).pack(pady=10)

def reset_data():
    if messagebox.askyesno("Reset", "Delete ALL attendance data?"):
        cur.execute("DELETE FROM attendance")
        cur.execute("DELETE FROM extra_holidays")
        conn.commit()
        update_calendar()
        update_analyzer()

ctk.CTkButton(settings_tab, text="Reset Attendance Data", fg_color=ABSENT, command=reset_data).pack(pady=10)

# ================= EXIT =================
root.protocol("WM_DELETE_WINDOW", lambda: (conn.close(), root.destroy()))
root.mainloop()
