import subprocess


def generate_client_uuid() -> str:
    result = subprocess.run(['xray', 'uuid'], stdout=subprocess.PIPE, encoding='utf-8')
    return result.stdout.rstrip('\n')


def generate_server_keys() -> dict:
    result_run = subprocess.run(['xray', 'x25519'], stdout=subprocess.PIPE, encoding='utf-8')
    run_out = result_run.stdout
    out_strings = run_out.strip().split('\n')
    result = dict()
    for item in out_strings:
        raw_key_value = item.split(':')
        result[raw_key_value[0]] = raw_key_value[1].lstrip()
    return result


print('for test:')
print(generate_client_uuid())
print(generate_server_keys())
