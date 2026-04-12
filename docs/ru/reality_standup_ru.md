---
layout: default
---

RU / EN

Следующие действия предполагают, что у нас уже есть сервер с [настройками базовой безопасности](./server_base_security_ru.md)

Проверяем что порт не занят
```bash
sudo ss -tulpn | grep :443
```


Устанавливаем xray
```bash
sudo bash -c "$(curl -L https://github.com/XTLS/Xray-install/raw/main/install-release.sh)" @install
```


Проверяем установку
```bash
xray version
```


Проверим статус
```bash
sudo systemctl status xray
```


Сгенерируем uuid клиента
```bash
xray uuid
```


Генерируем приватный и публичный ключ
```bash
xray x25519
```


Создаем файл конфигурации
```bash
sudo nano /usr/local/etc/xray/config.json
```


Вставляем в него (заменяя ВАШ_UUID и ВАШ_PRIVATE_KEY)
```json
{
  "log": {
    "loglevel": "warning"
  },
  "inbounds": [
    {
      "port": 443,
      "protocol": "vless",
      "settings": {
        "clients": [
          {
            "id": "ВАШ_UUID",
            "flow": "xtls-rprx-vision"
          }
        ],
        "decryption": "none"
      },
      "streamSettings": {
        "network": "tcp",
        "security": "reality",
        "realitySettings": {
          "show": false,
          "dest": "google.com:443",
          "xver": 0,
          "serverNames": [
            "google.com",
            "://google.com"
          ],
          "privateKey": "ВАШ_PRIVATE_KEY",
          "shortIds": [
            "16",
            "a1b2c3d4"
          ]
        }
      }
    }
  ],
  "outbounds": [
    {
      "protocol": "freedom",
      "tag": "direct"
    }
  ]
}
```


Проверяем корректность конфига
```bash
xray run -c /usr/local/etc/xray/config.json -test
```


Запускаем xray
```bash
sudo systemctl restart xray
```


Проверяем, что xray активен
```bash
sudo systemctl status xray
```


Проверяем, что xray занял порт
```bash
sudo ss -tulpn | grep :443
```


Формируем для клиента ссылку по шаблону
```
vless://ВАШ_UUID@IP_СЕРВЕРА:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=google.com&fp=chrome&pbk=ВАШ_PUBLIC_KEY&sid=16&type=tcp&headerType=none#MyServer
```


Далее эту ссылку используем в клиентском приложении.
