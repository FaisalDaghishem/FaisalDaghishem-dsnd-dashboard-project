from .query_base import QueryBase


class Employee(QueryBase):
    name = "employee"

    def names(self):
        return self.query(
            """
            SELECT first_name || ' ' || last_name AS full_name, employee_id
            FROM employee
            ORDER BY full_name
            """
        )

    def username(self, id):
        return self.query(
            """
            SELECT first_name || ' ' || last_name AS full_name
            FROM employee
            WHERE employee_id = ?
            """,
            (id,),
        )

    def model_data(self, id):
        return self.pandas_query(
            """
            SELECT SUM(positive_events) AS positive_events,
                   SUM(negative_events) AS negative_events
            FROM employee
            JOIN employee_events USING (employee_id)
            WHERE employee.employee_id = ?
            """,
            (id,),
        )
