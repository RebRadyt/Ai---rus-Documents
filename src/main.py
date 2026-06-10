#!/usr/bin/env python3
import sys
from presentation.cli_interface import CLIInterface
from presentation.gui_interface import GUIInterface

def main():
    if len(sys.argv) > 1:
        # Запуск через CLI
        cli = CLIInterface()
        cli.run()
    else:
        # Запуск через GUI
        gui = GUIInterface()
        gui.run()

if __name__ == "__main__":
    main()
