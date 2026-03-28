# AliasVault

AliasVault is a CLI utility for developers to manage and store complex, long-running terminal commands locally in a secure, flat-file encrypted vault. Instead of memorizing obscure flags for database migrations, Docker cleanup, or git workflows, users can define their command aliases with placeholders in a YAML or JSON file. The tool acts as a command runner that allows users to search for aliases by tag, preview the command string, and execute it directly from their terminal with prompted input for variables, effectively turning repetitive CLI tasks into a personal library of executable shortcuts.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd aliasvault
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start AliasVault.

## Project Structure

```
├── cli.py
├── vault.py
├── crypto.py
├── executor.py
├── config.py
├── requirements.txt
└── README.md
```

## Modules

- **entrypoint**: Core module for entrypoint functionality.
- **core**: Core module for core functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
