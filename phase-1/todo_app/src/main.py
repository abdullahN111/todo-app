"""
Main entry point for the In-Memory Python Console Todo Application.
"""
import sys
import signal
import os
import inspect

# Get the directory containing this file
current_dir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
# Get the parent directory (todo_app)
parent_dir = os.path.dirname(current_dir)
# Add it to the path so we can import from src
sys.path.insert(0, parent_dir)

from src.operations import TodoOperations
from src.cli_interface import CLIInterface
from src.errors import TodoError


def signal_handler(sig, frame):
    """
    Handle interrupt signals (like Ctrl+C) gracefully.
    """
    print('\n\nReceived interrupt signal. Exiting gracefully...')
    sys.exit(0)


def main():
    """
    Main function to run the todo application.
    """
    # Register signal handler for graceful exit
    signal.signal(signal.SIGINT, signal_handler)

    print("Starting In-Memory Python Console Todo Application...")
    print("Press Ctrl+C to exit at any time.")

    try:
        # Initialize the todo operations (in-memory storage)
        todo_ops = TodoOperations()

        # Initialize the CLI interface
        cli = CLIInterface(todo_ops)

        # Run the application
        cli.run()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Exiting...")
    except TodoError as e:
        print(f"\nA todo application error occurred: {e}")
        print("Exiting application...")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Exiting application...")
    finally:
        print("\nApplication terminated. All in-memory data has been lost.")


if __name__ == "__main__":
    main()