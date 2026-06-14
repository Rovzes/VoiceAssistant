import json
import pandas as pd
import os

def create_table(data):

    try:
        filename = data['name']
        parameters = data['parameters']
        observations = data['observations']
    except KeyError:
        print("Incorrect JSON")
        return

    owrite = ''
    if os.path.exists(f"result/{filename}.xlsx"):
        print("File exists already")
        while owrite != 'y' and owrite != 'n':
            owrite = input("Do you want to overwrite it [y/n]?")
    if owrite == 'n': return

    rows = []
    for obs in observations:
        row = {'id': obs['id']}
        for param_name in obs['values'].keys():
            param_value = obs['values'][param_name]
            row[param_name] = param_value
        rows.append(row)

    df = pd.DataFrame(rows)
    columns_order = ['id'] + parameters
    df = df[columns_order]
    df.to_excel(f"result/{filename}.xlsx", index=False, sheet_name='Исследования')


def update_table(data):
    try:
        filename = data['name']
        observations = data['observations']
    except KeyError:
        print("Incorrect JSON")
        return

    if not os.path.exists(f"result/{filename}.xlsx"):
        print("File doesn't exist")
        return

    excel_path = f"result/{filename}.xlsx"
    df = pd.read_excel(excel_path)

    flat_updates = []
    for obs in observations:
        row = {"id": obs["id"]}
        row.update(obs["values"])
        flat_updates.append(row)

    df_updates = pd.DataFrame(flat_updates)

    df.set_index("id", inplace=True)
    df_updates.set_index("id", inplace=True)

    df.update(df_updates)
    df.reset_index(inplace=True)

    df.to_excel(excel_path, index=False)


def delete_table(data):
    try:
        filename = data['name']
    except KeyError:
        print("Incorrect JSON")
        return

    if os.path.exists(f"jsons/{filename}.json"):
        os.remove(f"jsons/{filename}.json")
    else:
        print("File doesn't exist")


def execute(filename):
    filename = filename.split(".")[0]
    with open(f"jsons/{filename}.json", encoding="utf-8") as f:
        data = json.load(f)

    try:
        intent = data['INTENT']
    except KeyError:
        print("Incorrect JSON")
        return

    match intent:
        case "create":
            create_table(data)
        case "update":
            update_table(data)
        case "delete":
            delete_table(data)
