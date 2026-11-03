from fasthtml.common import Div, Input, Label

from .base_component import BaseComponent


class Radio(BaseComponent):

    def __init__(self, values, name, hx_get="", hx_target="", selected=""):
        self.values = values
        self.name = name
        self.hx_get = hx_get
        self.hx_target = hx_target
        self.selected = selected

    def build_component(self, entity_id, model):
        children = []
        for value in self.values:
            children.append(
                Input(
                    type="radio",
                    id=value.lower(),
                    name=self.name,
                    value=value,
                    hx_get=self.hx_get,
                    hx_target=self.hx_target,
                    checked="checked" if value == model.name.title() else "",
                )
            )
            children.append(Label(value, _for=value.lower()))
        return children

    def outer_div(self, component):
        return Div(*component)
