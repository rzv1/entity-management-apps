# Entity Management Apps

This repository is a collection of university-style projects around entity management, written in multiple languages.
It is not one single app, but a set of separate apps grouped in one place.

## What you can find here

- **Java**: a JavaFX project (`Java/duck-race`) with users, ducks, events, friendships, and more.
- **Python**: a console-based app (`Python/src`) for managing students, labs, and assignments.
- **C**: a C project (`C`) with layered structure (domain/repo/service/ui) and tests.
- **C++**: a C++ project (`C++`) with GUI + service/repository/domain logic.

## Folder structure

```text
entity-management-apps/
├── Java/
│   └── duck-race/
├── Python/
│   ├── src/
│   └── Testare/
├── C/
└── C++/
```

## How to run (quick guide)

### Java (`Java/duck-race`)

- Requires JDK 17.
- Uses Gradle wrapper.
- Run from the `Java/duck-race` folder:

```bash
./gradlew run
```

> Note: database connection is configured in `src/main/resources/config.properties`.

### Python (`Python/src`)

- Run from the `Python` folder:

```bash
python src/main.py
```

- Tests are in `Python/Testare`.

### C (`C`)

- Compile sources with your C compiler and run the generated executable.
- Tests are included and executed from `main.c`.

### C++ (`C++`)

- Compile with a C++ compiler and Qt support (GUI project).
- The app also runs internal tests from `main.cpp` before starting the GUI.

## Notes

- These projects were developed for learning/practice.
- Code style and architecture may differ between folders.
- Feel free to explore each folder independently.