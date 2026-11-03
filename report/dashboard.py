import matplotlib.pyplot as plt
import pandas as pd
from fasthtml.common import H1, FastHTML, RedirectResponse, serve

from employee_events import Employee, Team

from base_components import BaseComponent, DataTable, Dropdown, MatplotlibViz, Radio
from combined_components import CombinedComponent, FormGroup
from utils import load_model


class ReportDropdown(Dropdown):
    def build_component(self, entity_id, model):
        self.label = model.name.title()
        return super().build_component(entity_id, model)

    def component_data(self, entity_id, model):
        return model.names()


class Header(BaseComponent):
    def build_component(self, entity_id, model):
        return H1(f"{model.name.title()} Performance")


class LineChart(MatplotlibViz):
    def visualization(self, entity_id, model):
        df = model.event_counts(entity_id).fillna(0)
        df["event_date"] = pd.to_datetime(df["event_date"])
        df = df.set_index("event_date").sort_index().cumsum()
        df.columns = ["Positive", "Negative"]

        fig, ax = plt.subplots()
        df.plot(ax=ax)
        self.set_axis_styling(ax, bordercolor="black", fontcolor="black")
        ax.set_title("Cumulative Event Counts")
        ax.set_xlabel("Date")
        ax.set_ylabel("Events")
        return fig


class BarChart(MatplotlibViz):
    predictor = load_model()

    def visualization(self, entity_id, model):
        data = model.model_data(entity_id).fillna(0)
        probabilities = self.predictor.predict_proba(data)[:, 1]
        risk = probabilities.mean() if model.name == "team" else probabilities[0]

        fig, ax = plt.subplots()
        ax.barh([""], [risk])
        ax.set_xlim(0, 1)
        ax.set_title("Predicted Recruitment Risk", fontsize=20)
        self.set_axis_styling(ax, bordercolor="black", fontcolor="black")
        return fig


class NotesTable(DataTable):
    def component_data(self, entity_id, model):
        return model.notes(entity_id)


class DashboardFilters(FormGroup):
    id = "top-filters"
    action = "/update_data"
    method = "POST"

    children = [
        Radio(
            values=["Employee", "Team"],
            name="profile_type",
            hx_get="/update_dropdown",
            hx_target="#selector",
        ),
        ReportDropdown(id="selector", name="user-selection"),
    ]


class Report(CombinedComponent):
    children = [
        Header(),
        DashboardFilters(),
        LineChart(),
        BarChart(),
        NotesTable(),
    ]


app = FastHTML()


@app.get("/")
def index():
    return Report()("1", Employee())


@app.get("/employee/{id}")
def employee_page(id: str):
    return Report()(id, Employee())


@app.get("/team/{id}")
def team_page(id: str):
    return Report()(id, Team())


@app.get("/update_dropdown")
def update_dropdown(r):
    dropdown = DashboardFilters.children[1]
    model = Team() if r.query_params["profile_type"] == "Team" else Employee()
    return dropdown(None, model)


@app.post("/update_data")
async def update_data(r):
    data = await r.form()
    profile_type = data["profile_type"].lower()
    return RedirectResponse(f"/{profile_type}/{data['user-selection']}", status_code=303)


serve()
