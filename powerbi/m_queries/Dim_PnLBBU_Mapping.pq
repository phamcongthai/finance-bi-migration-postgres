let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Dim_PnLBBU_Mapping"]}[Data]
in
    Data
