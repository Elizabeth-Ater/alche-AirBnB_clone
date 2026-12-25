# AirBnB clone - The console

## Description

This is the first step towards building a full web application, an AirBnB clone. It provides a command interpreter to manage the application's objects, and a file storage engine that saves them to a JSON file. Later stages (HTML/CSS templating, database storage, API and front-end integration) will build on it.

Objects are serialized and deserialized as follows:

`Instance <-> Dictionary <-> JSON string <-> File`

## Classes

- `BaseModel`: parent class that handles `id`, `created_at`, `updated_at`, serialization and deserialization
- `User`, `State`, `City`, `Place` and other classes that inherit from `BaseModel`
- `FileStorage`: stores objects in a JSON file and reloads them

## The command interpreter

The interpreter is built with Python's `cmd` module. It works like a shell, limited to managing the project's objects.

### Requirements

- Ubuntu 20.04 LTS
- Python 3.8.5

### How to start it

```bash
git clone https://github.com/Elizabeth-Ater/alche-AirBnB_clone.git
cd alche-AirBnB_clone
./console.py
```

### How to use it

Interactive mode:

```
$ ./console.py
(hbnb) help
(hbnb) quit
$
```

Non-interactive mode:

```bash
echo "help" | ./console.py
```

### Commands

| Command | Description | Usage |
|---|---|---|
| `help` | Shows available commands | `help [command]` |
| `quit` | Exits the console | `quit` |
| `EOF` | Exits the console (Ctrl+D) | `EOF` |
| `create` | Creates an object and prints its id | `create <class>` |
| `show` | Prints one object | `show <class> <id>` |
| `destroy` | Deletes an object | `destroy <class> <id>` |
| `all` | Prints all objects, or all of one class | `all [class]` |
| `update` | Adds or changes an attribute | `update <class> <id> <attribute> "<value>"` |
| `count` | Counts the objects of a class | `<class>.count()` |

### Examples

Replace `<id>` with the id printed by `create`.

```
(hbnb) create User
(hbnb) show User <id>
(hbnb) update User <id> first_name "Betty"
(hbnb) all User
(hbnb) User.count()
(hbnb) destroy User <id>
(hbnb) quit
```

## Testing

Run all the unit tests:

```bash
python3 -m unittest discover tests
```

Run a single test file:

```bash
python3 -m unittest tests/test_models/test_base_model.py
```

## Authors

- Elizabeth Ater
- Jacinta Wacuka Ngugi

See the [AUTHORS](./AUTHORS) file.