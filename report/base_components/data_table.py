from fasthtml.common import Table, Td, Th, Tr

from .base_component import BaseComponent


class DataTable(BaseComponent):

    def build_component(self, entity_id, model):
        data = self.component_data(entity_id, model)
        header = Tr(*(Th(column) for column in data.columns))
        rows = [Tr(*(Td(value) for value in row)) for row in data.to_numpy()]
        return Table(header, *rows)
