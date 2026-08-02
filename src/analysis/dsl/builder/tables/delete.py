class DropTableBuilder:
    def __call__(self, db_full_name) ->str :
        return f"DROP TABLE IF EXISTS {db_full_name}"


DropTable = DropTableBuilder()
