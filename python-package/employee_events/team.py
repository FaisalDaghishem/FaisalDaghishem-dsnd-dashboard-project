from .query_base import QueryBase


class Team(QueryBase):
    name = "team"

    def names(self):
        return self.query("SELECT team_name, team_id FROM team ORDER BY team_name")

    def username(self, id):
        return self.query("SELECT team_name FROM team WHERE team_id = ?", (id,))

    def model_data(self, id):
        return self.pandas_query(
            """
            SELECT SUM(positive_events) AS positive_events,
                   SUM(negative_events) AS negative_events
            FROM team
            JOIN employee_events USING (team_id)
            WHERE team.team_id = ?
            GROUP BY employee_id
            """,
            (id,),
        )
