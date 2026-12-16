# Compact legends for crossed categories

When a figure shows a grid of combinations, prefer a legend that explains each independent visual encoding once. For example, three datasets drawn with different line styles and three components drawn in different colors can use two legend entries with three symbols each. List the labels in the same order as their symbols so the mapping is easy to read.

In Matplotlib, group proxy artists in tuples and use `HandlerTuple(ndivide=None)` to draw each tuple side by side within one legend entry. Build the handles from the styles used in the plot. If a combination has its own meaning or the grouped key would be ambiguous, label that combination explicitly.

```python
from matplotlib.legend_handler import HandlerTuple
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

dataset_styles = [("signal", "-"), ("BK18", "--"), ("BK24", ":")]
component_colors = [("CMB", "k"), ("sync", "C0"), ("dust", "C1")]

line_handles = tuple(Line2D([], [], color="0.25", linestyle=style) for _, style in dataset_styles)
color_handles = tuple(Patch(facecolor=color) for _, color in component_colors)
dataset_label = " / ".join(name for name, _ in dataset_styles)
component_label = " / ".join(name for name, _ in component_colors)

ax.legend(
    [line_handles, color_handles],
    [dataset_label, component_label],
    handler_map={tuple: HandlerTuple(ndivide=None)},
    handlelength=4,
)
```
