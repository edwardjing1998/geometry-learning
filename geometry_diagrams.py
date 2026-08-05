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

    # Calculate where the two triangle sides intersect.
    # left + t*u = right + s*v
    ux, uy = math.cos(left_angle), math.sin(left_angle)
    vx, vy = math.cos(right_angle), math.sin(right_angle)

    determinant = vx * uy - ux * vy

    t = (
        (right[0] - left[0])
        * (-vy)
        / determinant
    )

    apex = (
        left[0] + t * ux,
        left[1] + t * uy,
    )

    return left, right, apex


def create_diagram(step):
    left, right, apex = _intersection()

    # Increase the figure height to leave room for the equation panel.
    fig, ax = plt.subplots(
        figsize=(9.6, 6.2),
        facecolor="#f8fafc",
    )

    ax.set_facecolor("#f8fafc")

    # Draw parallel lines L1 and L2.
    ax.plot(
        [-4.5, 4.5],
        [2.4, 2.4],
        color=INK,
        linewidth=2.6,
    )

    ax.plot(
        [-4.5, 4.5],
        [apex[1], apex[1]],
        color=INK,
        linewidth=2.6,
    )

    # Label the parallel lines.
    ax.text(
        -4.35,
        2.62,
        "$L_1$",
        fontsize=17,
        color=INK,
    )

    ax.text(
        -4.35,
        apex[1] + 0.22,
        "$L_2$",
        fontsize=17,
        color=INK,
    )

    ax.text(
        4.05,
        2.62,
        "parallel",
        fontsize=11,
        color=MUTED,
        ha="right",
    )

    # Draw the two triangle sides.
    ax.plot(
        [left[0], apex[0]],
        [left[1], apex[1]],
        color=BLUE,
        linewidth=4,
    )

    ax.plot(
        [right[0], apex[0]],
        [right[1], apex[1]],
        color=BLUE,
        linewidth=4,
    )

    # Draw the three triangle points.
    ax.scatter(
        *zip(left, right, apex),
        s=45,
        color=INK,
        zorder=5,
    )

    # Step 2 and later: show the two known angles.
    if step >= 2:
        left_angle_arc = Arc(
            left,
            1.25,
            1.25,
            theta1=305,
            theta2=360,
            color=ORANGE,
            linewidth=3,
        )

        right_angle_arc = Arc(
            right,
            1.25,
            1.25,
            theta1=180,
            theta2=245,
            color=ORANGE,
            linewidth=3,
        )

        ax.add_patch(left_angle_arc)
        ax.add_patch(right_angle_arc)

        ax.text(
            left[0] + 0.75,
            left[1] - 0.47,
            "55°",
            fontsize=18,
            color=ORANGE,
            weight="bold",
        )

        ax.text(
            right[0] - 1.25,
            right[1] - 0.47,
            "65°",
            fontsize=18,
            color=ORANGE,
            weight="bold",
        )

    # Step 3 and later: show the missing angle X.
    if step >= 3:
        missing_angle_arc = Arc(
            apex,
            1.4,
            1.4,
            theta1=55,
            theta2=115,
            color=GREEN,
            linewidth=3,
        )

        ax.add_patch(missing_angle_arc)

        ax.text(
            apex[0],
            apex[1] + 0.9,
            "X",
            fontsize=22,
            color=GREEN,
            weight="bold",
            ha="center",
        )

    # Define the equation for steps 4 and 5.
    equation = None
    equation_color = INK

    if step == 4:
        equation = "55° + 65° + X = 180°"

    elif step == 5:
        equation = "X = 180° − 55° − 65° = 60°"
        equation_color = GREEN

    # Display the equation in a separate panel below the diagram.
    # fig.text() uses figure coordinates instead of geometry coordinates,
    # preventing the equation from overlapping line L2.
    if equation:
        fig.text(
            0.5,
            0.055,
            equation,
            fontsize=21,
            color=equation_color,
            ha="center",
            va="center",
            weight="bold",
            bbox={
                "boxstyle": "round,pad=0.55",
                "facecolor": "white",
                "edgecolor": "#cbd5e1",
                "linewidth": 1.4,
            },
        )

    titles = {
        1: "Observe the diagram",
        2: "Identify the two known interior angles",
        3: "What is the missing angle X?",
        4: "Use the triangle angle-sum rule",
        5: "Solution: X = 60°",
    }

    ax.set_title(
        titles[step],
        fontsize=22,
        color=INK,
        pad=18,
        weight="bold",
    )

    ax.set_xlim(-4.7, 4.7)
    ax.set_ylim(apex[1] - 0.5, 3.15)
    ax.set_aspect("equal")
    ax.axis("off")

    # Reserve the bottom 20% of the figure for the equation panel.
    fig.subplots_adjust(
        left=0.04,
        right=0.96,
        top=0.88,
        bottom=0.20,
    )

    return fig