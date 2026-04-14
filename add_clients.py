import json
import subprocess
from enum import Enum
from dataclasses import dataclass

from  xray_standup import generate_client_uuid


DEFAULT_SERVER_NAME = 'my_server'
DEFAULT_CLIENTS_URL_FILE_NAME = 'clients_urls.txt'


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


def get_server_ip() -> str:
    result = subprocess.run(['curl', '-4', 'icanhazip.com'], stdout=subprocess.PIPE, encoding='utf-8')
    return result.stdout.strip()


def generate_server_config(config: dict) -> ServerConfig:
    ip = get_server_ip()
    if config['inbounds']['streamSettings']['security'] == 'reality': 
        server_type = 'reality'
    server_config = ServerConfig(
        ip=ip,
        port=config['inbounds']['port'],
        type=server_type,
        private_key='',
        public_key=''
    )
    return server_config


def add_clients_to_config(clients_pull: list, config: dict) -> dict:
    for client in clients_pull:
        config['inbounds']['clients'].append(new_client)
    return config


def generate_clients_url_file(
        clients_pull:list,
        server_config: ServerConfig,
        output_file=DEFAULT_CLIENTS_URL_FILE_NAME,
        server_name=DEFAULT_SERVER_NAME
    ) -> None:
    urls = list()
    for client in clients_pull:
        url = ''
    with open(output_file, 'w', encoding='utf-8') as f:
        for url in urls:
            f.write(url)


def write_config(config: dict, config_file: str) -> None:
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    print(f'execute {__file__}')
    # in: --config [config.json(path)] --count [count of new clients (default=0(nothing to do))] --output (optional) [output_file_path]
    # out: clients_urls.txt
    # parse args
    # generate pull of new clients (use xray uuid)
    # read config.json
    # generate server config
    # generate pull of urls for new clients
    # add clients to config
    # write new config to config.json
