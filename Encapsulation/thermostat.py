class Thermostat:
    def __init__(self, room_name: str, temperature: int = 24):
        self.__room_name = room_name
        self.__is_locked = False

        # Initial temperature validation (clamp between 16 and 30)
        if temperature < 16:
            self.__temperature = 16
        elif temperature > 30:
            self.__temperature = 30
        else:
            self.__temperature = temperature

    def set_temperature(self, new_temp: int):
        if self.__is_locked:
            print("Child Lock is ON! Cannot change temperature.")
            return

        if 16 <= new_temp <= 30:
            self.__temperature = new_temp
            print(f"[{self.__room_name}] Temperature updated to {self.__temperature}°C.")
        else:
            print("Error: Temperature must be between 16°C and 30°C!")

    def get_temperature(self) -> int:
        return self.__temperature

    def toggle_lock(self, master_code: str):
        if master_code == "9999":
            self.__is_locked = not self.__is_locked
            status = "ON" if self.__is_locked else "OFF"
            print(f"[{self.__room_name}] Child Lock is now {status}.")
        else:
            print("Invalid Master Code!")


if __name__ == "__main__":
    # 1. Object banav: initial temp 10 -> 16 set thavu joie
    ac = Thermostat("Living Room", 10)
    print("1. Initial temp (given 10):", ac.get_temperature())
    assert ac.get_temperature() == 16

    # 2. Range bahar set karvani try (35 -> Error)
    print("2. Set temp 35:")
    ac.set_temperature(35)
    assert ac.get_temperature() == 16

    # 3. Valid temp set kar (22 -> Update)
    print("3. Set temp 22:")
    ac.set_temperature(22)
    assert ac.get_temperature() == 22

    # 4. Child Lock ON kar ("9999")
    print("4. Toggle lock with 9999:")
    ac.toggle_lock("9999")

    # 5. Lock ON chhe tyare temp change karvani try (25 -> Block)
    print("5. Try setting temp 25 while locked:")
    ac.set_temperature(25)
    assert ac.get_temperature() == 22

    # 6. Direct private attribute overwrite karvani try (ac.__temperature = 5)
    ac.__temperature = 5
    print("6. After direct ac.__temperature = 5, ac.get_temperature():", ac.get_temperature())
    assert ac.get_temperature() == 22

    print("\nAll 6 test conditions passed!")