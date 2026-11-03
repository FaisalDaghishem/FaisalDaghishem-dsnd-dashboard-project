from employee_events import Employee, Team


def test_employee_names_have_full_name_and_id():
    names = Employee().names()
    assert len(names) > 0
    full_name, employee_id = names[0]
    assert " " in full_name
    assert isinstance(employee_id, int)


def test_team_names():
    assert len(Team().names()) > 0


def test_event_counts_columns():
    df = Employee().event_counts(1)
    assert list(df.columns) == ["event_date", "positive_events", "negative_events"]
    assert len(df) > 0


def test_notes_columns():
    df = Team().notes(1)
    assert list(df.columns) == ["note_date", "note"]


def test_model_data_shapes():
    assert Employee().model_data(1).shape == (1, 2)
    assert Team().model_data(1).shape[1] == 2
