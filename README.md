# Ansible Collection — my_own_namespace.yandex_cloud_elk

Коллекция Ansible для создания текстовых файлов и управления их содержимым.

Версия: 1.0.0

## Состав коллекции

- `my_own_module` — собственный модуль управления текстовыми файлами.
- `create_file` — роль для создания файла с использованием разработанного модуля.
- `examples/` — примеры использования коллекции.

## Требования

- Ansible Core >= 2.21.0
- Python 3.12
- Linux

## Сборка коллекции

```bash
ansible-galaxy collection build
```

## Установка коллекции

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
```

## Параметры модуля

| Параметр | Тип | Обязательный | Описание |
|---|---|---|---|
| path | path | Да | Путь к создаваемому файлу |
| content | str | Да | Содержимое файла |

Родительская директория должна существовать.
Модуль поддерживает check mode и обеспечивает идемпотентность.

## Пример использования модуля

```yaml
- name: Create text file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello from Ansible!"
```

## Переменные роли

| Переменная | Значение по умолчанию |
|---|---|
| create_file_path | ~/hw06-role-result.txt |
| create_file_content | Hello from my own Ansible role!\n |

## Пример использования роли

```yaml
---
- name: Create file
  hosts: localhost
  connection: local
  gather_facts: false
  roles:
    - role: my_own_namespace.yandex_cloud_elk.create_file
```

## Запуск примеров

```bash
ansible-playbook -i localhost, examples/single_task.yml
ansible-playbook -i localhost, examples/site.yml
```

## Лицензия

GPL-3.0-or-later

## Автор

[lackerok](https://github.com/lackerok)
