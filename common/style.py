"""Chart style shared by the scripts: navy and light blue, no gridlines."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, LBLUE, GREY = "#1F3864", "#00A8E7", "#7F7F7F"

def new_axes(width=6.0, height=3.2):
    fig, ax = plt.subplots(figsize=(width, height), dpi=200)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(GREY)
    ax.spines["bottom"].set_color(GREY)
    ax.tick_params(labelsize=8, length=3, colors="black")
    return fig, ax
