MENU = {
    "1": {
        "label": "Report a technical issue",
        "response": "You have selected technical issue reporting.",
        "exit": False,
    },
    "2": {
        "label": "Report an outage",
        "response": "You have selected outage reporting.",
        "exit": False,
    },
    "3": {
        "label": "Track an existing incident",
        "response": "You have selected incident tracking.",
        "exit": False,
    },
    "4": {
        "label": "Exit",
        "response": "Thank you for contacting IT Support.",
        "exit": True,
    },
}


def display_menu(menu: dict) -> None:
    for option, details in menu.items():
        print(f"{option}. {details['label']}")


def get_valid_selection(valid_options: dict) -> str:
    while True:
        choice = input("Please select an option: ").strip()

        if choice in valid_options:
            return choice

        print("Invalid choice. Try again!")


def main() -> None:
    normalize_text(" my outlook!!!   not working?? ")

    # print("\nWelcome to IT Support Chatbot")

    # try:
    #     while True:
    #         display_menu(MENU)

    #         selection = get_valid_selection(MENU)
    #         selected_option = MENU[selection]

    #         print(selected_option["response"])

    #         if selected_option["exit"]:
    #             break

    #         print()

    # except (KeyboardInterrupt, EOFError):
    #     print("\nOperation cancelled.")


if __name__ == "__main__":
    main()