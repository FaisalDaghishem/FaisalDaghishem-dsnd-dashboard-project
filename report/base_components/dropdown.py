from fasthtml.common import Div, Label, Option, Select

from .base_component import BaseComponent


class Dropdown(BaseComponent):

    def __init__(self, id="selector", name="entity-selection", label=""):
        self.id = id
        self.name = name
        self.label = label

    def build_component(self, entity_id, model):
        options = [
            Option(text, value=value, selected="selected" if str(value) == entity_id else "")
            for text, value in self.component_data(entity_id, model)
        ]
        return Select(*options, name=self.name)

    def outer_div(self, child):
        return Div(
            Label(self.label, _for=self.id),
            child,
            id=self.id,
        )
