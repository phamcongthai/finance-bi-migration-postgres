let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Raw_Data_Revenue"]}[Data]
in
    Data
