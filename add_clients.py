import json
from enum import Enum
from dataclasses import dataclass

from  xray_standup import generate_client_uuid


@dataclass
class ServerType(Enum):
    REALITY = 'reality'
    XTLS = 'xtls'


@dataclass
class ServerConfig:
    ip: str
    port: str
    type: ServerType = 'reality'
    private_key: str | None = None
    public_key: str | None = None


def generate_clients_pull(count) -> list:
    clients = list()
    for _ in range(count):
        client_uuid = generate_client_uuid()
        client = {'id': client_uuid, 'flow': 'xtls-rprx-vision'}
        clients.append(client)
    return clients


def read_config(config_file: str) -> dict:
    with open(config_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
    return config


def generate_server_config(config: dict):
    ip = ''  # ?????????????????????
    if config['inbounds']['streamSettings']['security'] == 'reality': 
       server_type = 'reality'
    server_config = ServerConfig(
        ip='',
        port=1,
        type=server_type,
        private_key='',
        public_key=''
    )
    return server_config

"""
def add_client_to_config(client_uuid: str, config_file: str, email: str|None = None) -> None:
    with open(config_file, 'r', encoding='utf-8') as f:
        config = json.load(f)

    new_client = {'id': client_uuid, 'flow': 'xtls-rprx-vision'}
    if email is not None:
        new_client['email'] = email
    config['inbounds']['clients'].append(new_client)

    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)
"""

def generate_client_url(clients_pull:list, server_config, server_name) -> str:
    pass


def write_config(config: dict, config_file: str):
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    print(f'execute {__file__}')
    # in: config.json(path) and count of new clients (default=0(nothing to do))
    # out: clients_urls.txt
    # generate pull of new clients (use xray uuid)
    # read config.json
    # generate server config
    # generate pull of urls for new clients
    # add clients to config
    # write new config to config.json
