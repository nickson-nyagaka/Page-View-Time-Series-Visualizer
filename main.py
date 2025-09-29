# main.py
import time_series_visualizer

# Run all visualizations (each function also saves its figure as .png)
if __name__ == "__main__":
    print("Generating line plot...")
    time_series_visualizer.draw_line_plot().savefig("line_plot.png")
    print("Saved line_plot.png")

    print("Generating bar plot...")
    time_series_visualizer.draw_bar_plot().savefig("bar_plot.png")
    print("Saved bar_plot.png")

    print("Generating box plots...")
    time_series_visualizer.draw_box_plot().savefig("box_plot.png")
    print("Saved box_plot.png")
