#!/usr/bin/env python3
"""
Todo Console Application
Entry point for the Phase I Todo Console App
"""
import sys
import os

# Add src to path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.cli.menu import main_menu

def main():
    """Main application entry point"""
    print("Starting Todo Console Application...")
    main_menu()

if __name__ == "__main__":
    main()