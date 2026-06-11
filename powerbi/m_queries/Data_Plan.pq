let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Data_Plan"]}[Data]
in
    Data
