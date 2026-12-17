# create_file

Роль создаёт текстовый файл с заданным содержимым
при помощи модуля my_own_module.

## Переменные

- create_file_path — путь к файлу.
- create_file_content — содержимое файла.

## Пример использования

```yaml
---
- name: Create file
  hosts: localhost
  connection: local
  gather_facts: false
  roles:
    - role: my_own_namespace.yandex_cloud_elk.create_file
      create_file_path: /tmp/test.txt
      create_file_content: "Hello World!"
```

## Зависимости

Внешние зависимости отсутствуют.
