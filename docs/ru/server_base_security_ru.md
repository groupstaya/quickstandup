---
layout: default
---

Итак у вас есть чистый сервер, скорее всего вы получили письмо в котором был ip адрес, и пароль от пользователя root. Посколько пароль был отправлен в письме от поддержки он уже скомпрометирован и первое, что нужно сделать зайдя на сервер - это поменять пароль от root.

Сменить пароль
```bash
passwd
```

Логиниться и работать от лица пользователя root - очень плохая практика, настоятельно рекомендуется создать нового пользователя:
```bash
sudo adduser <username>
```
и выдать пользователю права sudo (выполнять команды с правами root)
```bash
sudo usermod -aG sudo <username>
```

Проверка
```bash
su <username>
sudo --list
```
Должно быть: (ALL : ALL) ALL

Отключить вход root:
```bash
sudo nano /etc/ssh/sshd_config
```
установить: PermitRootLogin no

После правки конфига нужен рестарт ssh:
```bash
sudo systemctl restart ssh
```

Добавить публичный ключ:
```bash
mkdir -p ~/.ssh && chmod 700 ~/.ssh
touch ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
echo "ВАШ_СКОПИРОВАННЫЙ_КЛЮЧ" >> ~/.ssh/authorized_keys
```

Отключить вход по паролям:
```bash
sudo nano /etc/ssh/sshd_config
```
установить PasswordAuthentication no
* При этом должно быть: PubkeyAuthentication yes (включена аутентификация по ключам)

После правки конфига нужен рестарт ssh:
```bash
sudo systemctl restart ssh
```

Проверить, работает ли ssh на сокете
```bash
systemctl is-active ssh.socket
```
Если enabled, то
```bash
sudo systemctl edit ssh.socket
```
(выставить порт)

Открыть выбранный вами порт (в нашем случае 10022)
```bash
sudo ufw allow 10022/tcp
```

Применить изменения
```bash
sudo systemctl daemon-reload
sudo systemctl restart ssh.socket
```

Проверить какой порт занят
```bash
sudo ss -tulpn | grep ssh
```

Проверить работает ли ssh
```bash
sudo sshd -t
```

Проверить, что всё работает во второй сессии, при этом первую не закрывать, если не работает - включить аутентификацию по паролям


Закрыть порт 22
```bash
sudo ufw delete allow 22/tcp
```
