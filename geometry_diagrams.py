import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc


BLUE = "#2563eb"
ORANGE = "#f97316"
GREEN = "#16a34a"
INK = "#172033"
MUTED = "#64748b"


def _intersection():
    left_angle = math.radians(-55)
    right_angle = math.radians(180 + 65)
    left = (-3.2, 2.4)
    right = (3.2, 2.4)
    # left + t*u = right + s*v
    ux, uy = math.cos(left_angle), math.sin(left_angle)
    vx, vy = math.cos(right_angle), math.sin(right_angle)
    determinant = vx * uy - ux * vy
    t = ((right[0] - left[0]) * (-vy)) / determinant
    return left, right, (left[0] + t * ux, left[1] + t * uy)


def create_diagram(step):
    left, right, apex = _intersection()
    fig, ax = plt.subplots(figsize=(9.6, 5.4), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")

    ax.plot([-4.5, 4.5], [2.4, 2.4], color=INK, linewidth=2.6)
    ax.plot([-4.5, 4.5], [apex[1], apex[1]], color=INK, linewidth=2.6)
    ax.text(-4.35, 2.62, "$L_1$", fontsize=17, color=INK)
    ax.text(-4.35, apex[1] + 0.22, "$L_2$", fontsize=17, color=INK)
    ax.text(4.05, 2.62, "parallel", fontsize=11, color=MUTED, ha="right")

    ax.plot([left[0], apex[0]], [left[1], apex[1]], color=BLUE, linewidth=4)
    ax.plot([right[0], apex[0]], [right[1], apex[1]], color=BLUE, linewidth=4)
    ax.scatter(*zip(left, right, apex), s=45, color=INK, zorder=5)

    if step >= 2:
        ax.add_patch(Arc(left, 1.25, 1.25, theta1=305, theta2=360, color=ORANGE, linewidth=3))
        ax.add_patch(Arc(right, 1.25, 1.25, theta1=180, theta2=245, color=ORANGE, linewidth=3))
        ax.text(left[0] + 0.75, left[1] - 0.47, "55°", fontsize=18, color=ORANGE, weight="bold")
        ax.text(right[0] - 1.25, right[1] - 0.47, "65°", fontsize=18, color=ORANGE, weight="bold")

    if step >= 3:
        ax.add_patch(Arc(apex, 1.4, 1.4, theta1=55, theta2=115, color=GREEN, linewidth=3))
        ax.text(apex[0], apex[1] + 0.9, "X", fontsize=22, color=GREEN, weight="bold", ha="center")

    if step == 4:
        ax.text(0, -3.25, "55° + 65° + X = 180°", fontsize=21, color=INK, ha="center", weight="bold")
    elif step == 5:
        ax.text(0, -3.25, "X = 180° − 55° − 65° = 60°", fontsize=21, color=GREEN, ha="center", weight="bold")

    titles = {
        1: "Observe the diagram",
        2: "Identify the two known interior angles",
        3: "What is the missing angle X?",
        4: "Use the triangle angle-sum rule",
        5: "Solution: X = 60°",
    }
    ax.set_title(titles[step], fontsize=22, color=INK, pad=18, weight="bold")
    ax.set_xlim(-4.7, 4.7)
    ax.set_ylim(-3.65, 3.15)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    return fig
