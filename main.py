from datetime import date

class Habit:
    def __init__(self, habit_id, habit_name) -> None:
        self.id = habit_id
        self.name = habit_name
        self.logs = []

    def __str__(self) -> str:
        return self.name

class HabitTracker:
    def __init__(self) -> None:
        self.habits = []
        self.next_id = 0

    def add_habit(self, habit_name) -> bool:
        for habit in self.habits:
            if habit.name.casefold() == habit_name.casefold():
                return False

        self.next_id += 1
        new_habit = Habit(self.next_id, habit_name)
        self.habits.append(new_habit)
        return True

    def log_habit(self, habit: Habit, log_date: date) -> bool:
        if log_date not in habit.logs:
            habit.logs.append(log_date)
            return True
        return False

    def delete_habit(self, habit: Habit) -> None:
        self.habits.remove(habit)

class Validator:

    @staticmethod
    def get_valid_str_input(msg) -> str:
        while True:
            inp = input(msg).strip()

            if not inp:
                print("Cannot be empty. Try again!")
                continue

            return inp

    @staticmethod
    def get_valid_date(msg) -> date:
        while True:
            date_str = input(msg).strip()

            if not date_str:
                return date.today()

            try:
                _date = date.fromisoformat(date_str)
                if _date > date.today():
                    print("Cannot accept future dates.")
                    continue
                return _date

            except ValueError:
                print("Invalid input. Enter date in YYYY-MM-DD format (e.g., 2026-04-25)")
                continue

    @staticmethod
    def get_valid_choice(msg, options) -> int | None:
        if not options:
            print("No options available.")
            return None

        for index, item in enumerate(options, 1):
            print(f"{index}. {item}")

        end = len(options)
        while True:
            choice = input(msg)

            if not choice.isdecimal():
                print(f"Invalid input. Enter a number in range of (1 - {end})")
                continue

            choice = int(choice)
            if not 1 <= choice <= end:
                print(f"Invalid input. Enter a number in range of (1 - {end})")
                continue

            return choice - 1

class OperationManager:
    def __init__(self) -> None:
        self.habit_tracker = HabitTracker()
        self.validator = Validator()

    def show_menu_and_get_choice(self) -> int | None:
        print("\nMain Menu:")
        options = ["Add a new habit", "Log habit", "View habit logs", "Delete habit", "Exit"]
        choice = self.validator.get_valid_choice("Select an option: ", options)
        if choice is None:
            return
        return choice + 1

    def add_habit(self) -> None:
        habit_name = self.validator.get_valid_str_input("Enter new habit name: ")
        if self.habit_tracker.add_habit(habit_name):
            print("Habit added successfully!")
        else:
            print("Habit already exists!")

    def log_habit(self) -> None:
        habits = self.habit_tracker.habits
        if not habits:
            print("No habits added yet!")
            return

        log_date = self.validator.get_valid_date("Enter date to log (Press enter for today): ")
        habit_index = self.validator.get_valid_choice("Select habit to log: ", habits)
        if habit_index is None:
            return

        habit = habits[habit_index]
        log_status = self.habit_tracker.log_habit(habit, log_date)
        if log_status:
            print("Habit logged successfully!")
        else:
            print("Habit already logged.")

    def view_habit_logs(self) -> None:
        habits = self.habit_tracker.habits
        if not habits:
            print("No habits added yet!")
            return

        habit_index = self.validator.get_valid_choice("Select habit to view logs: ", habits)
        if habit_index is None:
            return

        habit = habits[habit_index]
        if habit.logs:
            for log in sorted(habit.logs):
                print(log)
            print(f"Total logs: {len(habit.logs)}")
        else:
            print("This habit has no logs yet.")

    def delete_habit(self) -> None:
        habits = self.habit_tracker.habits
        if not habits:
            print("No habits added yet!")
            return

        habit_index = self.validator.get_valid_choice("Select habit to delete: ", habits)
        if habit_index is None:
            return

        habit = habits[habit_index]
        self.habit_tracker.delete_habit(habit)
        print("Habit deleted successfully!")

def main():
    operation_manager = OperationManager()
    while True:
        choice = operation_manager.show_menu_and_get_choice()

        if choice == 1:
            operation_manager.add_habit()
        elif choice == 2:
            operation_manager.log_habit()
        elif choice == 3:
            operation_manager.view_habit_logs()
        elif choice == 4:
            operation_manager.delete_habit()
        elif choice == 5:
            break

if __name__ == "__main__":
    main()