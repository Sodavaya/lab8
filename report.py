def print_report(summary, errors):
    print("\n========== ОТЧЁТ ==========")

    print("\nРезультаты обработки:")
    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nОшибки:")
    if errors:
        for error in errors:
            print(f"- {error}")
    else:
        print("Ошибок нет.")

    print("==========================")