import tkinter as tk
from datetime import datetime, date, timedelta
from tkinter import ttk, messagebox
import db_scripts as db
from models import Users, CurrentUser


class LoginView(tk.Frame):
    def __init__(self, parent, app, on_switch, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_switch = on_switch
        self.app = app

        tk.Label(self, text="Login", font=("Arial", 16)).pack(pady=10)

        tk.Label(self, text="Email").pack()
        self.email_entry = ttk.Entry(self)
        self.email_entry.pack()

        tk.Label(self, text="Hasło").pack()
        self.password_entry = ttk.Entry(self, show="*")
        self.password_entry.pack()

        ttk.Button(self, text="Zaloguj", command=self.login).pack(pady=5)
        ttk.Button(self, text="Nie masz konta? Zarejestruj się",
                   command=lambda: on_switch("register")).pack()

    def login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()
        print(f"[DEBUG] Próba logowania: {email}, {password}")

        user = Users(email=email, password=password, username=None, unit_system=None, created_at=None, updated_at=None, id=None)
        curr_user = db.login_user(user)
        if curr_user is not None:
            self.app.current_user = curr_user
            self.on_switch("dashboard")


class RegisterView(tk.Frame):
    def __init__(self, parent, app, on_switch, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_switch = on_switch
        self.app = app

        tk.Label(self, text="Rejestracja", font=("Arial", 16)).pack(pady=10)

        tk.Label(self, text="Username").pack()
        self.username_entry = ttk.Entry(self)
        self.username_entry.pack()

        tk.Label(self, text="Email").pack()
        self.email_entry = ttk.Entry(self)
        self.email_entry.pack()

        tk.Label(self, text="Hasło").pack()
        self.password_entry = ttk.Entry(self, show="*")
        self.password_entry.pack()

        ttk.Button(self, text="Zarejestruj", command=self.register).pack(pady=5)
        ttk.Button(self, text="Masz już konto? Zaloguj się",
                   command=lambda: on_switch("login")).pack()

    def register(self):
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()
        print(f"[DEBUG] Rejestracja: {username}, {email}, {password}")

        user = Users(username=username, email=email, password=password, id=0, unit_system='metric', created_at=datetime.now(), updated_at=datetime.now())
        if db.register_user(user):
            self.on_switch("login")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.current_user: CurrentUser | None = None

        self.title("Fitness App")
        self.geometry("900x600")

        self.views = {}
        self.current_view = None

        self.views["login"] = LoginView(self, self, self.switch_view)
        self.views["register"] = RegisterView(self, self, self.switch_view)

        self.switch_view("login")

    def switch_view(self, name):
        if self.current_view:
            self.current_view.pack_forget()

        if name in self.views.keys():
            self.current_view = self.views[name]
            self.current_view.pack(fill="both", expand=True)
            return

        match name:
            case "dashboard":
                self.views["dashboard"] = DashboardView(self, self, self.switch_view)
            case "measurements":
                self.views["measurements"] = MeasurementsView(self, self, self.switch_view)
            case "calorie_tracker":
                self.views["calorie_tracker"] = CalorieTrackerView(self, self, self.switch_view)

        self.current_view = self.views[name]
        self.current_view.pack(fill="both", expand=True)


class DashboardView(tk.Frame):
    def __init__(self, parent, app, on_switch, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_switch = on_switch
        self.app = app

        tk.Label(self, text=f"Witaj: {self.app.current_user.username}!", font=("Arial", 16)).pack(pady=10)

        container = ttk.Frame(self)
        container.pack(fill="both", expand=True, padx=15, pady=15)

        measurements_frame = ttk.Frame(container, relief="groove")
        measurements_frame.grid(row=0, column=0, sticky="nsew")

        tk.Label(measurements_frame, text="Pomiary ciała", font=("Arial", 14, "bold")).pack(pady=(0, 10))
        tk.Label(measurements_frame, text="Śledź progres swojej sylwetki.").pack(pady=(0, 10))
        tk.Button(measurements_frame, text="Otwórz", command=lambda: self.on_switch("measurements")).pack()


        calorie_tracker_frame = ttk.Frame(container, relief="groove")
        calorie_tracker_frame.grid(row=0, column=1, sticky="nsew")

        tk.Label(calorie_tracker_frame, text="Licznik kalorii", font=("Arial", 14, "bold")).pack(pady=(0, 10))
        tk.Label(calorie_tracker_frame, text="Dodawaj posiłki i licz kalorie dziennie.").pack(pady=(0, 10))
        tk.Button(calorie_tracker_frame, text="Otwórz", command=lambda: self.on_switch("calorie_tracker")).pack()

        container.grid_columnconfigure(0, weight=3)
        container.grid_columnconfigure(1, weight=2)

        tk.Button(self, text="Wyloguj się", command=lambda: self.logout()).pack()

    def logout(self) -> None:
        messagebox_action = messagebox.askokcancel("Wylogowanie", "Czy na pewno chcesz się wylogować?", icon="warning")

        if messagebox_action:
            self.app.current_user = None
            self.on_switch("login")


class MeasurementsView(tk.Frame):
    def __init__(self, parent, app, on_switch, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_switch = on_switch
        self.app = app

        tk.Button(self, text="Powrót", command=lambda: self.on_switch("dashboard")).pack(anchor="w")

        tk.Label(self, text="Witaj w obwodach!").pack()


class CalorieTrackerView(tk.Frame):

    def __init__(self, parent, app, on_switch, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_switch = on_switch
        self.app = app

        CalorieTrackerDaysNavbarView(self, lambda d: print(f"Selected day: {d}")).pack()


        tk.Button(self, text="Powrót", command=lambda: self.on_switch("dashboard")).pack(anchor="w")

    # def on_day_select(self, selected_day):
    #     print(f"Selected day {selected_day}")



class CalorieTrackerDaysNavbarView(tk.Frame):
    def __init__(self, parent, on_day_select, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_day_select = on_day_select

        def get_monday(some_date: date):
            return some_date - timedelta(days=some_date.weekday())

        self.current_monday = get_monday(date.today())

        tk.Button(self, text="<", command=self.prev_week).pack(side="left")

        self.days_frame = ttk.Frame(self)
        self.days_frame.pack(side="left", expand=True)

        tk.Button(self, text=">", command=self.next_week).pack(side="right")

    def render_days(self):
        for widget in self.days_frame.winfo_children():
            widget.destroy()

        for i in range(7):
            day = self.current_monday + timedelta(days=i)
            btn = tk.Button(
                self.days_frame,
                text=day.strftime("%a\n%d.%m"),  # np. Mon\n21.08
                command=lambda d=day: self.on_day_select(d),
                width=8
            )
            btn.grid(row=0, column=i, padx=2, pady=2)

    def prev_week(self):
        self.current_monday -= timedelta(days=7)
        self.render_days()

    def next_week(self):
        self.current_monday += timedelta(days=7)
        self.render_days()




