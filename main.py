import json, os, random
from datetime import date, timedelta
from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.progressbar import ProgressBar
from kivy.core.window import Window

Window.clearcolor = (0.055, 0.075, 0.12, 1)

CURRICULUM = [
    ("Python Day 1", "Your first program", "print('Hello, future AI engineer!')",
     "Run the code. Change the message. Then print your name and one goal.",
     "print() displays information on the screen."),
    ("Python Day 2", "Variables: give information a name", "name = 'Learner'\nminutes = 20\nprint(name, minutes)",
     "Create variables for your name, age, and daily study minutes. Print them.",
     "A variable is a labelled box that stores a value."),
    ("Python Day 3", "Numbers and simple calculations", "hours = 2\nminutes = hours * 60\nprint(minutes)",
     "Calculate how many minutes are in 3 hours. Then calculate your weekly study time.",
     "Python can calculate with +, -, *, and /."),
    ("Python Day 4", "Strings and text", "topic = 'Python'\nprint('I am learning ' + topic)",
     "Create a sentence using two variables joined together.",
     "A string is text surrounded by quotes."),
    ("Python Day 5", "Lists: keep things together", "topics = ['Python', 'Math', 'Machine Learning']\nprint(topics[0])",
     "Make a list of 3 things you want to build. Print the second item.",
     "A list stores multiple values in order. Python starts counting at 0."),
    ("Python Day 6", "Make decisions with if", "score = 7\nif score >= 5:\n    print('Level up!')\nelse:\n    print('Try again!')",
     "Change score to 3, then 9. Observe which message appears.",
     "if lets your program choose what to do."),
    ("Python Day 7", "Mini project: study points", "minutes = 25\npoints = minutes // 5\nprint('You earned', points, 'XP')",
     "Make a tiny study-points calculator. Try different minute values.",
     "You have completed your first week. Review before moving on."),
]
MISSIONS = [
    "Run one code example and change one thing.",
    "Explain yesterday's idea in your own words.",
    "Solve one tiny coding challenge.",
    "Build something playful using what you know.",
    "Teach a concept aloud as if explaining to a friend.",
    "Review an old mistake and fix it.",
    "Take a victory lap: show someone what you made."
]

class MentorApp(App):
    def build(self):
        self.data_path = os.path.join(self.user_data_dir, "progress.json")
        self.state = self.load_state()
        self.root_box = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        self.show_home()
        return self.root_box

    def load_state(self):
        default = {"xp": 0, "completed": [], "notes": "", "last_day": "", "streak": 0, "low_energy": False}
        try:
            with open(self.data_path, "r", encoding="utf-8") as f:
                default.update(json.load(f))
        except Exception:
            pass
        return default

    def save_state(self):
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
        with open(self.data_path, "w", encoding="utf-8") as f:
            json.dump(self.state, f)

    def clear(self):
        self.root_box.clear_widgets()

    def label(self, text, size=16, color=(.92,.95,1,1), height=None):
        w = Label(text=text, font_size=sp(size), color=color, halign="left", valign="middle",
                  size_hint_y=None, height=dp(height or 54))
        w.bind(size=lambda inst, val: setattr(inst, "text_size", (val[0], None)))
        return w

    def btn(self, text, callback, height=48):
        b = Button(text=text, size_hint_y=None, height=dp(height),
                   background_normal="", background_color=(.15,.35,.65,1),
                   color=(1,1,1,1), font_size=dp(15))
        b.bind(on_release=lambda *_: callback())
        return b

    def page(self, title):
        self.clear()
        self.root_box.add_widget(self.label(title, 23, (0.45,0.78,1,1), 48))
        sc = ScrollView()
        self.content = BoxLayout(orientation="vertical", spacing=dp(9), size_hint_y=None, padding=(0,0,0,dp(16)))
        self.content.bind(minimum_height=self.content.setter("height"))
        sc.add_widget(self.content)
        self.root_box.add_widget(sc)
        nav = GridLayout(cols=3, size_hint_y=None, height=dp(48), spacing=dp(5))
        nav.add_widget(self.btn("Home", self.show_home, 44))
        nav.add_widget(self.btn("Learn", self.show_lesson, 44))
        nav.add_widget(self.btn("Coach", self.show_coach, 44))
        self.root_box.add_widget(nav)

    def show_home(self):
        self.page("AI MENTOR")
        done = len(self.state["completed"])
        level = 1 + self.state["xp"] // 100
        self.content.add_widget(self.label("Your mission: become an AI/ML builder, one small win at a time.", 16, height=70))
        self.content.add_widget(self.label(f"LEVEL {level}     XP {self.state['xp']}     Lessons {done}/{len(CURRICULUM)}", 17, (0.4,0.9,0.7), 42))
        p = ProgressBar(max=len(CURRICULUM), value=done, size_hint_y=None, height=dp(12))
        self.content.add_widget(p)
        self.content.add_widget(self.label("TODAY'S 20-MINUTE MISSION", 17, (1,.8,.35), 35))
        idx = min(done, len(CURRICULUM)-1)
        self.content.add_widget(self.label(CURRICULUM[idx][1] if done < len(CURRICULUM) else "Review or build your own mini project.", 19, height=55))
        self.content.add_widget(self.btn("Start today's lesson", self.show_lesson))
        self.content.add_widget(self.btn("I'm low energy — give me an easier mode", self.low_energy))
        self.content.add_widget(self.btn("I finished today's mission (+20 XP)", self.complete_mission))
        self.content.add_widget(self.label("RULE: Never miss twice. If you miss a day, restart with just 5 minutes. No guilt.", 14, (.75,.82,.92), 70))
        self.content.add_widget(self.label("Your study note", 16, height=32))
        note = TextInput(text=self.state.get("notes",""), hint_text="Write one thing you learned...", multiline=True,
                         size_hint_y=None, height=dp(90), background_color=(.12,.16,.23,1), foreground_color=(1,1,1,1))
        note.bind(text=lambda _, v: self.update_note(v))
        self.content.add_widget(note)

    def update_note(self, value):
        self.state["notes"] = value
        self.save_state()

    def show_lesson(self):
        self.page("TODAY'S LESSON")
        idx = min(len(self.state["completed"]), len(CURRICULUM)-1)
        day, title, code, task, explain = CURRICULUM[idx]
        self.content.add_widget(self.label(day + "  •  " + title, 19, (1,.8,.35), 60))
        self.content.add_widget(self.label("Understand this:", 16, (0.45,.78,1), 34))
        self.content.add_widget(self.label(explain, 16, height=65))
        self.content.add_widget(self.label("Try this code in Google Colab:", 16, (0.45,.78,1), 38))
        self.content.add_widget(self.label(code, 15, (0.6,1,.75), max(90, code.count("\\n")*25+40)))
        self.content.add_widget(self.label("YOUR CHALLENGE", 16, (1,.8,.35), 36))
        self.content.add_widget(self.label(task, 16, height=100))
        self.content.add_widget(self.btn("Mark lesson complete (+30 XP)", self.complete_lesson))
        self.content.add_widget(self.btn("I need a hint", lambda: self.popup_text("Hint", "Read the example one line at a time. Change just one value, run it again, and observe what changed.")))

    def complete_lesson(self):
        idx = len(self.state["completed"])
        if idx < len(CURRICULUM):
            self.state["completed"].append(idx)
            self.state["xp"] += 30
            self.save_state()
        self.popup_text("Nice work!", "Lesson progress saved. You earned 30 XP. Small consistent wins become real skills.")
        self.show_home()

    def complete_mission(self):
        self.state["xp"] += 20
        self.save_state()
        self.popup_text("Mission logged", "You earned 20 XP. Stop here if you need to. Consistency matters more than long sessions.")
        self.show_home()

    def low_energy(self):
        self.state["low_energy"] = True
        self.save_state()
        self.page("LOW-ENERGY MODE")
        self.content.add_widget(self.label("You don't need to force a 2-hour session.", 19, (1,.8,.35), 60))
        self.content.add_widget(self.label("Do this 5-minute reset:", 17, height=38))
        for line in ["1. Sit up, drink water, and stretch for 30 seconds.",
                     "2. Read one short concept from today's lesson.",
                     "3. Run one tiny code example or explain it aloud.",
                     "4. Stop and take a guilt-free break." ]:
            self.content.add_widget(self.label(line, 16, height=62))
        self.content.add_widget(self.btn("I did the 5-minute reset (+10 XP)", self.low_energy_done))
        self.content.add_widget(self.btn("I'm too tired — schedule rest", self.show_home))

    def low_energy_done(self):
        self.state["xp"] += 10
        self.save_state()
        self.popup_text("That counts!", "You kept the habit alive. Rest is part of learning.")
        self.show_home()

    def show_coach(self):
        self.page("YOUR MENTOR")
        self.content.add_widget(self.label("I'm your structured learning coach. I won't shame you for missing a day. We'll make the next step smaller.", 17, height=100))
        self.content.add_widget(self.label("Choose what is happening right now:", 16, (0.45,.78,1), 40))
        options = [
            ("I'm bored", "Switch to a mini-project or challenge. Build something visible instead of watching another lesson."),
            ("I feel sleepy", "Take a 10-minute break, drink water, move around, and return for just 5 minutes. If you are genuinely sleepy, sleep; don't fight your body."),
            ("This is too difficult", "Reduce the task. Copy the example, change one value, run it, then explain one line. Ask for help with the exact error."),
            ("I missed several days", "No punishment and no catch-up marathon. Restart with one 5-minute task today."),
            ("I don't understand the code", "Read one line at a time. Predict what it does, run it, compare the result, and write down the confusing part.")
        ]
        for name, answer in options:
            self.content.add_widget(self.btn(name, lambda a=answer, n=name: self.popup_text(n, a), 50))
        self.content.add_widget(self.label("Mentor note: This starter app works offline. It uses prepared coaching prompts, not a live AI model. You can later connect an AI API if you choose and have access.", 13, (.72,.79,.9), 100))

    def popup_text(self, title, message):
        from kivy.uix.popup import Popup
        box = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(10))
        box.add_widget(Label(text=message, color=(.1,.12,.18), halign="left"))
        close = Button(text="Got it", size_hint_y=None, height=dp(45))
        box.add_widget(close)
        pop = Popup(title=title, content=box, size_hint=(.88,.48))
        close.bind(on_release=pop.dismiss)
        pop.open()

def sp(value):
    return dp(value)

if __name__ == "__main__":
    MentorApp().run()
