import subprocess
import re
import sys
from typing import Dict, Any, List

class CommandExecutor:
    """
    Handles the parsing, variable injection, and execution of command aliases.
    """

    @staticmethod
    def extract_placeholders(command_string: str) -> List[str]:
        """
        Extracts variable placeholders defined in the format {{variable_name}}.
        """
        return re.findall(r"\{\{(\w+)\}\}", command_string)

    @staticmethod
    def inject_variables(command_string: str, inputs: Dict[str, str]) -> str:
        """
        Replaces {{key}} placeholders with values provided by the user.
        """
        result = command_string
        for key, value in inputs.items():
            result = result.replace(f"{{{{{key}}}}}", value)
        return result

    @classmethod
    def execute(cls, alias_name: str, command_template: str, variables: Dict[str, str] = None) -> int:
        """
        Processes and executes the command in the user's shell environment.
        Returns the process exit code.
        """
        try:
            # Inject user provided variables if present
            final_command = cls.inject_variables(command_template, variables or {})
            
            print(f"[*] Executing '{alias_name}': {final_command}")

            # Use shell=True to support pipes, redirects, and environment expansion
            process = subprocess.Popen(
                final_command,
                shell=True,
                executable='/bin/bash' if sys.platform != 'win32' else None,
                stdout=sys.stdout,
                stderr=sys.stderr,
                stdin=sys.stdin
            )
            
            process.communicate()
            return process.returncode

        except Exception as e:
            print(f"[!] Execution error in '{alias_name}': {e}", file=sys.stderr)
            return 1

    @classmethod
    def get_user_input(cls, command_template: str) -> Dict[str, str]:
        """
        Prompts the user for values for all identified placeholders.
        """
        placeholders = cls.extract_placeholders(command_template)
        user_inputs = {}

        if not placeholders:
            return user_inputs

        print(f"[*] Command requires input for: {', '.join(placeholders)}")
        for var in placeholders:
            val = input(f"  > Enter value for '{var}': ").strip()
            user_inputs[var] = val
            
        return user_inputs