import base64
import io

import matplotlib
import matplotlib.pyplot as plt
from fasthtml.common import Img

from .base_component import BaseComponent

matplotlib.use("Agg")
matplotlib.rcParams["savefig.transparent"] = True
matplotlib.rcParams["savefig.format"] = "png"


def matplotlib2fasthtml(func):
    def wrapper(*args, **kwargs):
        fig = plt.figure()
        func(*args, **kwargs)

        buffer = io.BytesIO()
        plt.savefig(buffer)
        buffer.seek(0)
        encoded = base64.b64encode(buffer.read()).decode()

        plt.close(fig)
        plt.close("all")
        return Img(src=f"data:image/png;base64,{encoded}")
    return wrapper


class MatplotlibViz(BaseComponent):

    @matplotlib2fasthtml
    def build_component(self, entity_id, model):
        return self.visualization(entity_id, model)

    def visualization(self, entity_id, model):
        pass

    def set_axis_styling(self, ax, bordercolor="white", fontcolor="white"):
        ax.title.set_color(fontcolor)
        ax.xaxis.label.set_color(fontcolor)
        ax.yaxis.label.set_color(fontcolor)

        ax.tick_params(color=bordercolor, labelcolor=fontcolor)
        for spine in ax.spines.values():
            spine.set_edgecolor(bordercolor)

        for line in ax.get_lines():
            line.set_linewidth(4)
            line.set_linestyle("dashdot")
