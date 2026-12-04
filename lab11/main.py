import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path(__file__).resolve().parent / "charts"
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]


def draw_library(ax):
    ax.plot(days, visitors, marker="o")
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid(True)


def draw_courses(ax):
    bars = ax.bar(courses, students)
    ax.bar_label(bars, padding=3)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)


# Задание 1. Посещения библиотеки
fig, ax = plt.subplots(figsize=(8, 4))
draw_library(ax)
fig.tight_layout()
fig.savefig(charts / "01_library.png")
plt.close(fig)

# Задание 2. Выбор факультативов
fig, ax = plt.subplots(figsize=(8, 4))
draw_courses(ax)
fig.tight_layout()
fig.savefig(charts / "02_courses.png")
plt.close(fig)
