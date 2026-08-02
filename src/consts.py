from typing import Literal


class Constants:
    roles = Literal["teacher", "no_register", "admin", "children", "admin_of_school", "parent"]

    levels = Literal["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]
    letters = Literal["A", "B", "C", "D", "F", "G", "V", "Z", "W", "M"]
    admin_roles_for_actions = ["admin", "admin_of_school"]
    rate_limit = 10
    pr_name = "e_diary"
    redoc_url = True
    doc_url = True
    custom_log_file = "../storage/security.log"

    @property
    def SQL_FORMAT(self) -> tuple:
        # pyrefly: ignore [missing-attribute]
        return tuple(self.roles.__args__)
    @property
    def SQL_FORMAT_LEVEL(self) -> tuple:
        # pyrefly: ignore [missing-attribute]
        return tuple(self.levels.__args__)
    @property
    def SQL_FORMAT_LETTERS(self) -> tuple:
        # pyrefly: ignore [missing-attribute]
        return tuple(self.letters.__args__)


consts = Constants()

if __name__ == "__main__":
    print(consts.levels)
