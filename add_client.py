import json


def add_client_to_config(client_uuid: str, config_file: str, email: str|None = None) -> None:
    with open(config_file, 'r', encoding='utf-8') as f:
        config = json.load(f)

    new_client = {'id': client_uuid, 'flow': 'xtls-rprx-vision'}
    if email is not None:
        new_client['email'] = email
    config['inbounds']['clients'].append(new_client)

    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


def generate_client_url(client_uuid:str, server_config, type='reality') -> str:
    pass


if __name__ == "__main__":
    print(f'execute {__file__}')
