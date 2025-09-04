# Receiptrix
# Coded by: Veer Shah

# Import Statements: Bring in external libraries for different functionality

import tkinter as tk  # GUI Library: Used to create the main user interface

from tkinter import ttk  # Advanced GUI: Used mainly for the sidebar and enhanced widgets

import os  # File System: Used mainly to store and manage files

from PIL import Image, ImageTk  # Image Processing: Used for loading and displaying images

import math  # Mathematics: Used for rounding numbers and calculating pixel positions

import csv  # Data Files: Used to read and write CSV data files

from tkinter import messagebox  # User Messages: Used for showing message boxes to users

from datetime import datetime  # Date/Time: Used for handling dates and times


class ReceiptrixApp:  # Main Class: Stores the entire application and all its functions
    def __init__(self):  # Initialisation Method: Sets up the application when it starts
        """
        Method to set up the application when it first starts.

        This method handles the complete application setup by:
        1. Creating the main window with proper size and settings
        2. Loading user preferences from saved files
        3. Setting up colour themes for light and dark modes
        4. Creating data storage structures for users and records
        5. Loading images and applying initial styling

        The method uses GUI configuration, file operations, and data structures
        to prepare the application for user interaction.
        """
        # Main Window Creation: Make the base window for the application
        self.root = tk.Tk()  # Tkinter object: Main application window

        # Window Configuration: Set basic window properties
        self.root.title("Receiptrix")  # String: Window title displayed in title bar
        self.root.geometry("1920x1080")  # String: Initial window size specification

        # Settings Loading: Load the user's dark mode preference from file
        self.dark_mode = self.load_settings()  # Boolean: Dark mode preference from saved file

        # Theme Application: Set background colour based on user preference
        # Conditional Logic: Choose background colour based on dark mode setting
        if self.dark_mode:  # Boolean: Check if dark mode is enabled
            self.root.configure(bg='#000000')  # Hex colour: Black background for dark mode
        else:
            self.root.configure(bg='#02066F')  # Hex colour: Blue background for light mode

        # Window Behaviour: Configure how the window can be resized and displayed
        self.root.resizable(False, False)  # Boolean: Make window non-resizable
        self.root.state('zoomed')  # String: Maximise the window
        self.root.attributes('-fullscreen', True)  # Boolean: Make window fullscreen

        # Data Storage: Create dictionaries and lists to store application data
        self.users_pw_dict = {}  # Dictionary: Store usernames and passwords using key-value pairs
        self.user_income = []  # List: Store the current user's income records
        self.user_expense = []  # List: Store the current user's expense records
        self.buttons_expense = []  # List: Store expense button widgets for updates
        self.buttons_income = []  # List: Store income button widgets for updates

        # Theme System: Dictionary structure to store colour schemes for different themes
        self.themes = {  # Dictionary: Contains all theme colour configurations
            'light': {  # Dictionary key: Light theme colour settings
                'whitebg': {'bg': '#FFFFFF', 'fg': '#000000'},  # White background with black text
                'bluebg': {'bg': '#02066F', 'fg': '#FFFFFF'}  # Blue background with white text
            },
            'dark': {  # Dictionary key: Dark theme colour settings
                'whitebg': {'bg': '#000000', 'fg': '#FFFFFF'},  # Black background with white text
                'bluebg': {'bg': '#000000', 'fg': '#FFFFFF'}  # Black background with white text
            }
        }

        # Widget Management: Dictionary to organise widgets by background type for theme changes
        self.widgets = {  # Dictionary: Organised widget storage for theme application
            'whitebg': {  # Dictionary key: Widgets that use white/light backgrounds
                'frames': [],  # List: Frame widgets for white background areas
                'labels': [],  # List: Label widgets for white background areas
                'buttons': [],  # List: Button widgets for white background areas
                'checkbuttons': [],  # List: Checkbox widgets for white background areas
                'entries': [],  # List: Entry widgets for white background areas
                'seperators': [],  # List: Separator widgets for white background areas
                'canvases': [],  # List: Canvas widgets for white background areas
                'toplevels': []  # List: Popup window widgets for white background areas
            },
            'bluebg': {  # Dictionary key: Widgets that use blue/dark backgrounds
                'frames': [],  # List: Frame widgets for blue background areas
                'labels': [],  # List: Label widgets for blue background areas
                'buttons': [],  # List: Button widgets for blue background areas
                'checkbuttons': [],  # List: Checkbox widgets for blue background areas
                'entries': [],  # List: Entry widgets for blue background areas
                'seperators': [],  # List: Separator widgets for blue background areas
                'canvases': [],  # List: Canvas widgets for blue background areas
                'toplevels': []  # List: Popup window widgets for blue background areas
            }
        }

        # Image Loading: Load all image files so they can be used throughout the app
        self.init_logos()  # Method call: Load and prepare all image assets

        # Interface Preparation: Update window and apply styling before showing content
        self.root.update_idletasks()  # GUI update: Process any pending window operations
        self.apply_theme()  # Method call: Apply current theme colours to all widgets
        self.login_window()  # Method call: Show the login screen to start user interaction

    def background_login_pattern(self, parent):  # Method: Create tiled background pattern for login screens
        """
        Method to create a repeating background pattern for login and account creation screens.

        This method handles background creation by:
        1. Creating a canvas widget to draw the background
        2. Calculating how many image tiles are needed
        3. Drawing receipt images in a checkerboard pattern
        4. Handling errors if images can't be loaded
        5. Applying theme colours to the background

        Parameters:
        - parent: The parent widget to place the background on

        The method uses mathematical calculations, image positioning, and error handling
        to create an attractive tiled background pattern.
        """
        # GUI Preparation: Update the window before creating background
        self.root.update_idletasks()  # Interface update: Process pending window changes

        try:  # Error Handling: Attempt to create background with image tiles
            # Canvas Creation: Make a canvas widget to draw the background pattern
            self.main_canvas = tk.Canvas(self.root, bg="#02066F", highlightthickness=0)

            # Canvas Positioning: Place canvas to cover entire window
            self.main_canvas.place(x=0, y=0, relwidth=1, relheight=1)

            # Widget Registration: Add canvas to theme management system
            self.add_widget('bluebg', 'canvases', self.main_canvas)

            # Interface Update: Process canvas creation
            self.root.update_idletasks()

            # Window Dimensions: Set standard window size values
            window_width = 1920  # Integer: Standard window width in pixels
            window_height = 1080  # Integer: Standard window height in pixels

            # Tile Calculations: Work out how many image tiles fit across and down
            # Mathematical calculation: Divide window size by image size and add one for coverage
            num_cols = int((window_width / 384) + 1)  # Integer: Number of columns needed
            num_rows = int((window_height / 360) + 1)  # Integer: Number of rows needed

            # Pattern Creation: Draw images in a checkerboard pattern
            for r in range(num_rows):  # Loop: Go through each row position
                for c in range(num_cols):  # Loop: Go through each column position
                    # Checkerboard Logic: Only draw image if row plus column is even
                    if (r + c) % 2 == 0:  # Mathematical check: Even sum creates checkerboard
                        # Image Drawing: Place receipt image at calculated position
                        # Position calculation: Multiply grid position by image size
                        self.main_canvas.create_image(c * 384, r * 360,
                                                      image=self.receipt_photo, anchor="nw")

        # Error Management: Handle missing files or other image problems
        except (FileNotFoundError, Exception) as e:
            # Debug Output: Show error message for troubleshooting
            print(f"Background image error: {e}. Using plain blue background.")

            # Fallback Background: Create simple coloured background if images fail
            self.main_canvas = tk.Canvas(self.root, bg="#2E3B70", highlightthickness=0)

            # Canvas Positioning: Place fallback canvas over entire window
            self.main_canvas.place(x=0, y=0, relwidth=1, relheight=1)

            # Widget Registration: Add fallback canvas to theme system
            self.add_widget('bluebg', 'canvases', self.main_canvas)

        # Visual Finalisation: Apply theme colours and update display
        self.apply_theme()  # Method call: Apply current theme to background
        self.main_canvas.update_idletasks()  # Canvas update: Process all drawing operations

    def login_window(self):  # Method: Create and display the user login interface
        """
        Method to create and show the login screen interface.

        This method handles login screen creation by:
        1. Setting up the current page tracking
        2. Clearing any existing screen content
        3. Creating the background pattern
        4. Building the login form with labels and entry fields
        5. Adding submit and create account buttons
        6. Setting up keyboard shortcuts and theme application

        The method uses GUI layout, form creation, and event handling
        to provide a complete user login experience.
        """
        # Page Tracking: Set current page name for navigation purposes
        self.current_page_name = 'login'  # String: Page identifier for internal tracking

        # Interface Preparation: Update window and clear existing content
        self.root.update_idletasks()  # GUI update: Process pending window operations
        self.clear_screen()  # Method call: Remove all existing widgets from screen

        # Background Setup: Create decorative background pattern
        self.background_login_pattern(self.root)  # Method call: Draw tiled background

        # Main Container: Create frame to hold all login form elements
        self.container_frame = tk.Frame(self.root, bg="#FFFFFF", width=700, height=900,
                                        bd=3, relief="raised")
        # Container Positioning: Centre the login form on screen
        self.container_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Widget Registration: Add container frame to theme management
        self.add_widget('whitebg', 'frames', self.container_frame)

        # Application Title: Create large title label at top of login form
        self.login_app_name = tk.Label(self.container_frame, text="Receiptrix",
                                       font=("Arial", 80, ["bold", "underline", "italic"]),
                                       bg="#FFFFFF", fg='black')
        # Title Positioning: Place centred at 0.08 of the y-axis inside the frame
        self.login_app_name.place(relx=0.5, rely=0.08, anchor="center")
        # Theme Registration: Add title to theme system
        self.add_widget('whitebg', 'labels', self.login_app_name)

        # Page Heading: Create label showing current page name
        self.login_page_name = tk.Label(self.container_frame, text="Login",
                                        font=("Arial", 75), bg="#FFFFFF", fg='black')
        # Heading Positioning: Place centred at 0.24 of the y-axis inside the frame
        self.login_page_name.place(relx=0.5, rely=0.24, anchor="center")
        # Theme Registration: Add heading to theme system
        self.add_widget('whitebg', 'labels', self.login_page_name)

        # Username Label: Create label for username input field
        self.username_label = tk.Label(self.container_frame, text="Username:",
                                       font=("Arial", 27), bg="#FFFFFF", fg='black')
        # Label Positioning: Place at 0.35 of the axis and anchor to the right at 0.38 of the y-axis
        self.username_label.place(relx=0.35, rely=0.38, anchor="e")
        # Theme Registration: Add username label to theme system
        self.add_widget('whitebg', 'labels', self.username_label)

        # Username Entry: Create input field for username
        self.username_entry = tk.Entry(self.container_frame, font=("Arial", 19),
                                       bg="#FFFFFF", fg='black', relief="solid", width=25)
        # Entry Positioning: Place at 0.36 of the x axis and anchor to the left at 0.38 of the y-axis
        self.username_entry.place(relx=0.36, rely=0.38, anchor="w")
        # Theme Registration: Add username entry to theme system
        self.add_widget('whitebg', 'entries', self.username_entry)

        # Password Label: Create label for password input field
        self.password_label = tk.Label(self.container_frame, text="Password:",
                                       font=("Arial", 27), bg="#FFFFFF", fg='black')
        # Label Positioning: Place at 0.35 of the axis and anchor to the right at 0.48 of the y-axis
        self.password_label.place(relx=0.35, rely=0.48, anchor="e")
        # Theme Registration: Add password label to theme system
        self.add_widget('whitebg', 'labels', self.password_label)

        # Password Entry: Create input field for password with hidden text
        self.password_entry = tk.Entry(self.container_frame, font=("Arial", 19),
                                       bg="#FFFFFF", fg='black', show="*", relief="solid", width=25)
        # Entry Positioning: Place at 0.36 of the axis and anchor to the left at 0.48 of the y-axis
        self.password_entry.place(relx=0.36, rely=0.48, anchor="w")
        # Theme Registration: Add password entry to theme system
        self.add_widget('whitebg', 'entries', self.password_entry)

        # Submit Button: Create button to validate and submit login credentials
        self.submit_login_button = tk.Button(self.container_frame, text="Submit",
                                             font=("Arial", 35), bg="#fffef1", fg='black',
                                             relief="groove",
                                             command=self.validate_login_creds, width=15, height=2,cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Place centred insdie the container frame at 0.65 of the y-axis
        self.submit_login_button.place(relx=0.5, rely=0.65, anchor="center")
        # Theme Registration: Add submit button to theme system
        self.add_widget('whitebg', 'buttons', self.submit_login_button)

        # No Account Label: Create text asking if user needs to create account
        self.no_account_label = tk.Label(self.container_frame, text="Haven't got an account yet?",
                                         font=("Arial", 19), bg="#FFFFFF", fg='black')
        # Label Positioning: place centred insdie the container frame at 0.8 of the y-axis
        self.no_account_label.place(relx=0.5, rely=0.8, anchor="center")
        # Theme Registration: Add question label to theme system
        self.add_widget('whitebg', 'labels', self.no_account_label)

        # Create Account Button: Create button to navigate to account creation screen
        self.create_account_button = tk.Button(self.container_frame, text="Create Account",
                                               font=("Arial", 18), bg="#fffef1", fg='black',
                                               relief="groove",
                                               command=self.create_account_window, width=20, height=2, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Centre inside the container frame at 0.9 of the y-axis
        self.create_account_button.place(relx=0.5, rely=0.9, anchor="center")
        # Theme Registration: Add create account button to theme system
        self.add_widget('whitebg', 'buttons', self.create_account_button)

        # Keyboard Shortcuts: Set up Enter key to submit login form
        self.root.unbind('<Return>')  # Event cleanup: Remove existing Enter key bindings
        # Event Binding: Make Enter key trigger submit button
        self.root.bind('<Return>', lambda event: self.submit_login_button.invoke())
        self.root.bind('<Escape>',
                       lambda event: self.root.destroy())  # v1.6 change: added escape key binding to close window

        # Visual Finalisation: Apply current theme colours to all login widgets
        self.apply_theme()  # Method call: Update all widget colours based on current theme

    def create_account_window(self):  # Method: Create and display the account registration interface
        """
        Method to create and display the account registration interface.

        This method handles account creation screen setup by:
        1. Setting up page tracking and clearing existing content
        2. Creating the decorative background pattern
        3. Building the registration form with input fields and validation
        4. Adding navigation controls and keyboard shortcuts
        5. Applying theme styling and layout management
        6. Providing user guidance and form submission handling

        The method uses GUI layout management, form creation, and user interaction
        to provide a complete account registration experience with proper validation.
        """
        # Page Management: Set current page identifier for navigation tracking
        self.current_page_name = 'create account'  # String: Page name for internal navigation system

        # Interface Preparation: Update GUI and clear previous screen content
        self.root.update_idletasks()  # GUI update: Process any pending window operations
        self.clear_screen()  # Method call: Remove all existing widgets from display

        # Background Creation: Add decorative tiled pattern behind registration form
        self.background_login_pattern(self.root)  # Method call: Create receipt image background

        # Main Container: Create frame to hold all registration form elements
        self.register_frame = tk.Frame(self.root, bg="#FFFFFF", width=700, height=900,
                                       bd=3, relief="raised")
        # Container Positioning: Centre the registration form on screen
        self.register_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Widget Registration: Add main frame to theme management system
        self.add_widget('whitebg', 'frames', self.register_frame)

        # Application Title: Create large styled heading showing app name with emphasis
        self.title_label = tk.Label(self.register_frame, text="Receiptrix",
                                    font=("Arial", 80, ["bold", "underline", "italic"]),
                                    bg="white", fg="black")
        # Title Positioning: Place centred at 0.1 of the y-axis
        self.title_label.place(relx=0.5, rely=0.1, anchor="center")
        # Theme Management: Register title label for colour updates
        self.add_widget('whitebg', 'labels', self.title_label)

        # Page Heading: Create label showing current page purpose with large font
        self.create_account_label = tk.Label(self.register_frame, text="Create Account",
                                             font=("Arial", 50), bg="white", fg="black")
        # Heading Positioning: Place centred at 0.25 of the y-axis
        self.create_account_label.place(relx=0.5, rely=0.25, anchor="center")
        # Theme Registration: Add page heading to theme system
        self.add_widget('whitebg', 'labels', self.create_account_label)

        # Username Label: Create descriptive text for username input field
        self.Username_label = tk.Label(self.register_frame, text="Username:",
                                       font=("Arial", 25), bg="white", fg="black")
        # Label Positioning: Place at 0.35 of the x-axis and 0.35 of the y-axis, anchored to right
        self.Username_label.place(relx=0.35, rely=0.35, anchor="e")
        # Widget Registration: Add username label to theme management
        self.add_widget('whitebg', 'labels', self.Username_label)

        # Username Input: Create entry field for user to type desired username
        self.Username_entry = tk.Entry(self.register_frame, font=("Arial", 25),
                                       bg="white", fg="black", relief="solid")
        # Entry Positioning: Place at 0.36 of the x-axis and 0.35 of the y-axis, anchored to left
        self.Username_entry.place(relx=0.36, rely=0.35, anchor="w")
        # Theme System: Register username entry for colour changes
        self.add_widget('whitebg', 'entries', self.Username_entry)

        # Password Label: Create descriptive text for password input field
        self.Password_label = tk.Label(self.register_frame, text="Password:",
                                       font=("Arial", 25), bg="white", fg="black")
        # Label Positioning: Place at 0.35 of the x-axis and 0.43 of the y-axis, anchored to right
        self.Password_label.place(relx=0.35, rely=0.43, anchor="e")
        # Widget Management: Add password label to theme system
        self.add_widget('whitebg', 'labels', self.Password_label)

        # Password Input: Create entry field for user to type secure password
        self.Password_entry = tk.Entry(self.register_frame, font=("Arial", 25),
                                       bg="white", fg="black", relief="solid")
        # Entry Positioning: Place at 0.36 of the x-axis and 0.43 of the y-axis, anchored to left
        self.Password_entry.place(relx=0.36, rely=0.43, anchor="w")
        # Theme Registration: Add password entry to theme management
        self.add_widget('whitebg', 'entries', self.Password_entry)

        # Confirm Password Label: Create text for password confirmation field
        self.confirm_password_label = tk.Label(self.register_frame, text="Re-Enter PW:",
                                               font=("Arial", 25), bg="white", fg="black")
        # Label Positioning: Place at 0.35 of the x-axis and 0.51 of the y-axis, anchored to right
        self.confirm_password_label.place(relx=0.35, rely=0.51, anchor="e")
        # Theme System: Register confirm password label for styling
        self.add_widget('whitebg', 'labels', self.confirm_password_label)

        # Confirm Password Input: Create entry field to verify password matches
        self.confirm_password_entry = tk.Entry(self.register_frame, font=("Arial", 25),
                                               bg="white", fg="black", relief="solid")
        # Entry Positioning: Place at 0.36 of the x-axis and 0.51 of the y-axis, anchored to left
        self.confirm_password_entry.place(relx=0.36, rely=0.51, anchor="w")
        # Widget Registration: Add confirm password entry to theme management
        self.add_widget('whitebg', 'entries', self.confirm_password_entry)

        # Submit Button: Create button to validate inputs and create user account
        self.Submit_button = tk.Button(self.register_frame, text="Submit",
                                       font=("Arial", 35), bg="#fffef1", fg="black",
                                       width=15, height=2, relief="groove", command=self.password_match, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Place centred at 0.66 of the y-axis
        self.Submit_button.place(relx=0.5, rely=0.66, anchor="center")
        # Theme Management: Register submit button for colour updates
        self.add_widget('whitebg', 'buttons', self.Submit_button)

        # Existing Account Label: Create text asking if user already has account
        self.already_account_label = tk.Label(self.register_frame, text="Already have an account?",
                                              font=("Arial", 19), bg="white", fg="black")
        # Label Positioning: Palce centred at 0.8 of the y-axis
        self.already_account_label.place(relx=0.5, rely=0.8, anchor="center")
        # Widget Registration: Add question label to theme system
        self.add_widget('whitebg', 'labels', self.already_account_label)

        # Login Navigation Button: Create button to return to login screen
        self.Login_button = tk.Button(self.register_frame, text="Login",
                                      font=("Arial", 18), bg="#fffef1", relief="groove",
                                      fg="black", width=20, height=2, command=self.login_window, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Place centred at 0.9 of the y-axis
        self.Login_button.place(relx=0.5, rely=0.9, anchor="center")
        # Theme System: Register login button for styling updates
        self.add_widget('whitebg', 'buttons', self.Login_button)

        # Visual Styling: Apply current theme colours to all registration widgets
        self.apply_theme()  # Method call: Update widget appearance based on current theme

        # Keyboard Shortcuts: Set up Enter key to submit registration form
        self.root.unbind('<Return>')  # Event cleanup: Remove existing Enter key bindings
        # Event Binding: Make Enter key trigger submit button for user convenience
        self.root.bind('<Return>', lambda event: self.Submit_button.invoke())

    def clear_screen(self):
        """
        Method to clear all widgets from the screen and reset interface variables.

        This method handles complete screen cleanup by:
        1. Processing any pending GUI updates
        2. Clearing button reference lists
        3. Resetting navigation button variables
        4. Checking for and clearing frame references
        5. Destroying all child widgets from the root window

        The method uses attribute checking, variable reset, and widget destruction
        to prepare the interface for displaying new content.
        """
        # GUI Preparation: Process any pending interface updates
        self.root.update_idletasks()  # Interface update: Complete any waiting GUI operations

        # Button List Reset: Clear expense button reference list
        self.buttons_expense = []  # List: Empty the expense button storage array

        # Navigation Reset: Clear previous and next button references
        self.prev_button = None  # Object reference: Reset previous page button
        self.next_button = None  # Object reference: Reset next page button

        # Frame Cleanup: Check if specific frames exist and clear their references
        if hasattr(self, 'logbook_frame'):  # Boolean: Check if logbook frame attribute exists
            self.logbook_frame = None  # Object reference: Clear logbook frame reference

        if hasattr(self, 'button_frame_expense'):  # Boolean: Check if expense button frame exists
            self.button_frame_expense = None  # Object reference: Clear expense button frame

        if hasattr(self, 'nav_buttons'):  # Boolean: Check if navigation buttons frame exists
            self.nav_buttons = None  # Object reference: Clear navigation buttons frame

        # Widget Destruction: Remove all child widgets from the main window
        for widget in self.root.winfo_children():  # Widget iteration: Go through all child widgets
            widget.destroy()  # Widget removal: Delete each widget

    def validate_login_creds(self):  # Method: Check if entered login details are correct
        """
        Method to validate user login credentials against stored user data.
        This method handles login validation by:
        1. Getting username and password from entry fields
        2. Loading user data from CSV file into dictionary
        3. Checking if user file exists and username is registered
        4. Verifying password matches stored value
        5. Showing appropriate success or error messages
        6. Navigating to main window on successful login

        The method uses file operations, data validation, and user feedback
        to provide secure login functionality.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # User Input Collection: Get credentials from entry widgets
        self.username = self.username_entry.get()  # String: Username from input field
        password = self.password_entry.get()  # String: Password from input field

        # Data Loading: Convert user file data into dictionary format
        self.file_to_dict()  # Method call: Load user credentials from CSV file

        # File Existence Check: Verify user database file exists
        if os.path.exists("users&pw_file.csv"):  # Boolean: Check if user file exists
            # Username Validation: Check if entered username is registered
            if self.username in self.users_pw_dict:  # Boolean: Check username exists in dictionary
                # Password Verification: Compare entered password with stored password
                if self.users_pw_dict[self.username] == password:  # String comparison: Password match check
                    # Success Feedback: Show login success message to user
                    messagebox.showinfo("Success", "Login successful",
                                        parent=self.root)  # User notification: Success dialogue
                    # Navigation: Open main application window
                    self.main_window()  # Method call: Show home screen
                else:
                    # Error Feedback: Show incorrect password message
                    messagebox.showerror("Error", "Incorrect password",
                                         parent=self.root)  # User notification: Password error
            else:
                # Error Feedback: Show username not found message
                messagebox.showerror("Error", "Username not found",
                                     parent=self.root)  # User notification: Username error

    def password_match(self):  # Method: Verify passwords match and meet requirements
        """
        Method to validate password confirmation and user registration requirements.

        This method handles registration validation by:
        1. Getting password and confirmation password from entry fields
        2. Checking if both passwords match exactly
        3. Validating password length meets minimum requirements
        4. Validating username length meets minimum requirements
        5. Proceeding with user registration if all checks pass
        6. Showing appropriate error messages for validation failures

        The method uses string comparison, length validation, and conditional logic
        to ensure secure user registration.
        """
        # Interface Preparation: Process pending GUI updates
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Password Collection: Get password values from entry fields
        password = self.Password_entry.get()  # String: Main password from entry widget
        confirm_password = self.confirm_password_entry.get()  # String: Confirmation password from entry

        # Password Matching Check: Verify both passwords are identical
        if password == confirm_password:  # String comparison: Check passwords match exactly
            # Length Validation: Calculate password and username lengths
            length_of_password = len(password)  # Integer: Number of characters in password
            length_of_username = len(self.Username_entry.get())  # Integer: Username character count

            # Password Length Check: Ensure password meets minimum security requirements
            if length_of_password < 8:  # Integer comparison: Minimum 8 character requirement
                # Error Message: Show password too short error
                messagebox.showerror("Error", "Password must be at least 8 characters long", parent=self.root)
            # Username Length Check: Ensure username meets minimum requirements
            elif length_of_username < 4:  # Integer comparison: Minimum 4 character requirement
                # Error Message: Show username too short error
                messagebox.showerror("Error", "Username must be at least 4 characters long", parent=self.root)
            else:  # Validation Success: All requirements met
                # User Registration: Create new user account
                self.register_user()  # Method call: Add user to database
                # Navigation: Return to login screen
                self.login_window()  # Method call: Show login interface
        else:
            # Error Feedback: Show password mismatch error
            messagebox.showerror("Error", "Passwords don't match",
                                 parent=self.root)  # User notification: Mismatch error

    def register_user(self):  # Method: Add new user to the system database
        """
        Method to register a new user account in the system.

        This method handles user registration by:
        1. Getting username and password from entry fields
        2. Checking if user database file exists
        3. Verifying username is not already taken
        4. Adding new user credentials to CSV file
        5. Creating new file if database doesn't exist
        6. Showing appropriate success or error messages

        The method uses file operations, data validation, and error handling
        to provide secure user account creation.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # User Data Collection: Get registration details from entry fields
        username = self.Username_entry.get().strip()  # String: New username from entry widget # added .strip() to remove spaces from the start and the end of the username - v1.5 changes (beta)
        password = self.Password_entry.get().strip()  # String: New password from entry widget # added .strip() to remove spaces from the start and the end of the password - v1.5 changes (beta)

        # Database File Check: Verify if user database exists
        if os.path.exists("users&pw_file.csv"):  # Boolean: Check user database file exists
            # File Reading: Open database to check for existing usernames
            with open("users&pw_file.csv", "r") as f:  # File object: Open database for reading
                reader = csv.reader(f)  # CSV reader: Parse comma-separated values

                # Row Processing: Check each existing user record
                for row in reader:  # List: Individual user record from file
                    # Data Validation: Skip empty or incomplete rows
                    if len(row) < 2:  # Integer comparison: Ensure row has username and password
                        continue  # Control flow: Skip incomplete records

                    # Username Conflict Check: Verify username isn't already taken
                    if row[0] == username:  # String comparison: Check for duplicate username
                        # Error Message: Show username already exists error
                        messagebox.showerror("Error", "Username already exists", parent=self.root)
                        # Navigation: Return to account creation screen
                        self.create_account_window()  # Method call: Show registration form
                        return  # Early exit: Stop registration process

                # User Addition: Add new user to existing database
                with open("users&pw_file.csv", "a") as f:  # File object: Open for appending
                    writer = csv.writer(f)  # CSV writer: Handle comma-separated formatting
                    # Data Writing: Add username and password as new row
                    writer.writerow([username, password])  # List: Write user credentials
                    # Success Message: Show registration success notification
                    messagebox.showinfo("Success", "User registered successfully", parent=self.root)
        else:  # Database Creation: Handle case where user file doesn't exist
            # File Creation: Create new user database file
            with open("users&pw_file.csv", "w") as f:  # File object: Create new file for writing
                writer = csv.writer(f)  # CSV writer: Format data as comma-separated values
                # Data Writing: Add first user to new database
                writer.writerow([username, password])  # List: Write initial user credentials
                # Success Message: Show registration success notification
                messagebox.showinfo("Success", "User registered successfully", parent=self.root)

    def main_window(self):
        """
        Method to create and display the main home screen interface.

        This method handles home screen creation by:
        1. Setting up page tracking and clearing previous content
        2. Creating the main content frame and sidebar
        3. Adding application title and logo
        4. Creating income and expense navigation buttons
        5. Calculating and displaying financial totals
        6. Applying theme styling to all elements

        The method uses GUI layout, financial calculations, and widget creation
        to provide a comprehensive dashboard experience.
        """
        # Page Management: Set current page identifier for navigation
        self.current_page_name = 'home'  # String: Page name for internal tracking

        # Screen Preparation: Clear existing content and update interface
        self.clear_screen()  # Method call: Remove all previous widgets
        self.root.update_idletasks()  # GUI update: Process interface changes

        # Visual Setup: Apply theme and create navigation
        self.apply_theme()  # Method call: Update widget colours
        self.sidebar_generation()  # Method call: Create navigation menu

        # Main Content Area: Create frame to hold home screen elements
        self.main_window_content = tk.Frame(self.root, bg="#02066F", width=1790, height=670)
        # Content Positioning: Place frame next to sidebar
        self.main_window_content.place(x=132, y=0)
        # Widget Registration: Add content frame to theme system
        self.add_widget('bluebg', 'frames', self.main_window_content)

        # Application Title: Create large styled heading
        self.home_page_title = tk.Label(self.main_window_content, text="Receiptrix",
                                        font=("Arial", 85, "bold", "underline"),
                                        bg="#02066F", fg="white")
        # Title Positioning: Centre horizontally near top of content area
        self.home_page_title.place(relx=0.5, y=80, anchor="center")
        # Theme Management: Register title for colour updates
        self.add_widget('bluebg', 'labels', self.home_page_title)

        # Logo Preparation: Resize receipt image for display
        self.original_receipt_img = self.original_receipt_img.resize((200, 200))  # Tuple: New image dimensions

        # Logo Conversion: Convert PIL image to tkinter format
        self.homescreen_logo = ImageTk.PhotoImage(self.original_receipt_img)  # PhotoImage: Tkinter compatible image

        # Logo Display: Create label to show application logo
        self.home_page_logo = tk.Label(self.main_window_content, image=self.homescreen_logo, bg="#02066F")
        # Logo Positioning: Place in top-right corner of content area
        self.home_page_logo.place(x=1637, y=45, anchor="n")

        # Income Navigation: Create large button to access income features
        self.home_income_button = tk.Button(self.root, image=self.income_logo, text="Income",
                                            compound="top", font=("Arial", 52, "bold"),
                                            fg="white", bg="#000000", width=815, height=370,
                                            relief="groove", command=self.home_income, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Place on left side of lower screen area
        self.home_income_button.place(x=180, y=660)

        # Expense Navigation: Create large button to access expense features
        self.home_expense_button = tk.Button(self.root, image=self.expense_logo, text="Expense",
                                             compound="top", font=("Arial", 52, "bold"),
                                             fg="white", bg="#000000", width=815, height=370,
                                             relief="groove", command=self.home_expense, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Place on right side of lower screen area
        self.home_expense_button.place(x=1045, y=660)

        # Layout Control: Prevent content frame from resizing based on content
        self.main_window_content.pack_propagate(False)  # Boolean: Disable pack-based resizing
        self.main_window_content.grid_propagate(False)  # Boolean: Disable grid-based resizing

        # Net Total Label: Create text label for net financial total
        self.net_total_label = tk.Label(self.main_window_content, text="Net Total:",
                                        font=("Arial", 20), bg="#02066F", fg="white")
        # Label Positioning: Centre horizontally below title
        self.net_total_label.place(relx=0.5, y=195, anchor="center")
        # Theme Registration: Add label to theme system
        self.add_widget('bluebg', 'labels', self.net_total_label)

        # Financial Calculation: Calculate net total from income and expenses
        self.getnettotal()  # Method call: Compute net financial position

        # Net Total Display: Create large label showing calculated net total
        self.net_total_value = tk.Label(self.main_window_content, text='$' + str(self.nettotal),
                                        font=("Arial", 70, 'bold'))
        # Value Positioning: Centre prominently in middle of content area
        self.net_total_value.place(relx=0.5, rely=0.4, anchor="center")
        # Widget Registration: Add net total to theme system
        self.add_widget('bluebg', 'labels', self.net_total_value)

        # Income Label: Create text label for total income section
        self.income_value_lbl = tk.Label(self.main_window_content, text="Total Income:",
                                         font=("Arial", 20))
        # Label Positioning: Place in left portion of lower content area
        self.income_value_lbl.place(relx=0.253, y=500, anchor="center")
        # Theme Management: Register income label for styling
        self.add_widget('bluebg', 'labels', self.income_value_lbl)

        # Income Amount: Create label displaying total income value
        self.income_amount = tk.Label(self.main_window_content, text="$" + str(self.incometotal),
                                      font=("Arial", 60))
        # Amount Positioning: Place below income label
        self.income_amount.place(relx=0.253, y=580, anchor="center")
        # Widget Registration: Add income amount to theme system
        self.add_widget('bluebg', 'labels', self.income_amount)

        # Expense Label: Create text label for total expenses section
        self.expense_value_lbl = tk.Label(self.main_window_content, text="Total Expenses:",
                                          font=("Arial", 20))
        # Label Positioning: Place in right portion of lower content area
        self.expense_value_lbl.place(relx=0.747, y=500, anchor="center")
        # Theme Management: Register expense label for styling
        self.add_widget('bluebg', 'labels', self.expense_value_lbl)

        # Expense Amount: Create label displaying total expense value
        self.expense_amount = tk.Label(self.main_window_content, text="$" + str(self.expensetotal),
                                       font=("Arial", 60))
        # Amount Positioning: Place below expense label
        self.expense_amount.place(relx=0.747, y=580, anchor="center")
        # Widget Registration: Add expense amount to theme system
        self.add_widget('bluebg', 'labels', self.expense_amount)

        self.root.unbind('<Escape>')  # v1.6 change: Unbind escape key
        self.root.bind('<Escape>', lambda event: self.log_out())  # v1.6 change: Bind escape key to log_out function

        # Final Setup: Apply theme and update interface
        self.apply_theme()  # Method call: Update all widget colours
        self.root.update_idletasks()  # GUI update: Process final interface changes

    def getnettotal(self):  # Method: Calculate overall financial position
        """
        Method to calculate the net total by subtracting expenses from income.

        This method handles net total calculation by:
        1. Calling methods to get income and expense totals
        2. Subtracting expense total from income total
        3. Rounding result to 2 decimal places for currency display

        The method uses arithmetic operations and rounding
        to provide accurate financial summary information.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Data Collection: Get individual financial totals
        self.getincometotal()  # Method call: Calculate total income amount
        self.getexpensetotal()  # Method call: Calculate total expense amount

        # Net Calculation: Subtract expenses from income to get net position
        self.nettotal = self.incometotal - self.expensetotal  # Arithmetic: Income minus expenses

        # Precision Formatting: Round to 2 decimal places for currency display
        self.nettotal = round(self.nettotal, 2)  # Float: Rounded to 2 decimal places

    def getincometotal(self):  # Method: Calculate total income from user's income records
        """
        Method to calculate the total income amount from user's CSV file.

        This method handles income calculation by:
        1. Creating list to store individual income amounts
        2. Opening user's income CSV file if it exists
        3. Reading each row and extracting amount values
        4. Converting amounts to float and adding to list
        5. Summing all amounts to get total income
        6. Handling case where no income file exists

        The method uses file operations, data parsing, and arithmetic
        to provide accurate income total calculation.
        """
        # Data Storage: Create list to collect individual income amounts
        user_income_total_list = []  # List: Storage for income amount values
        user_income_total = 0  # Float: Running total initialised to zero

        # Filename Creation: Build user-specific income file name
        filename = self.username + "_income.csv"  # String: User's income file

        # File Existence Check: Verify user has income data file
        if os.path.exists(filename):  # Boolean: Check if income file exists
            # File Reading: Open income CSV file for processing
            with open(filename, "r", newline='') as f:  # File object: Income data file
                reader = csv.reader(f)  # CSV reader: Parse comma-separated data
                row_count = 0  # Integer: Track current row number

                # Row Processing: Read each income record from file
                for row in reader:  # List: Individual income record
                    row_count += 1  # Arithmetic: Increment row counter

                    # Header Skip: Skip first row containing column names
                    if row_count == 1:  # Integer comparison: Identify header row
                        continue  # Control flow: Skip header processing

                    # Data Validation: Ensure row has sufficient columns
                    if len(row) >= 4:  # Integer comparison: Minimum column requirement
                        amount = row[2]  # String: Amount value from third column
                        # Data Conversion: Convert string amount to float and store
                        user_income_total_list.append(float(amount))  # Type conversion: String to float
        else:
            # No File Handling: Set zero amount if no income file exists
            amount = 0  # Integer: Default amount when no data
            # Default Addition: Add zero to list for calculation consistency
            user_income_total_list.append(float(amount))  # Type conversion: Integer to float

        # Total Calculation: Sum all individual income amounts
        for amount in user_income_total_list:  # Float: Individual income amount
            user_income_total += amount  # Arithmetic: Add amount to running total

        # Result Storage: Store calculated total in instance variable
        self.incometotal = user_income_total  # Float: Final income total

    def getexpensetotal(self):  # Method: Calculate total expenses from user's expense records
        """
        Method to calculate the total expense amount from user's CSV file.

        This method handles expense calculation by:
        1. Processing GUI updates and initialising data structures
        2. Opening user's expense CSV file if it exists
        3. Reading each row and extracting expense amounts
        4. Converting string amounts to float values
        5. Summing all expense amounts to get total
        6. Handling case where no expense file exists

        The method uses file operations, data conversion, and arithmetic
        to provide accurate expense total calculation.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Data Initialisation: Set up storage for expense calculations
        user_expense_total_list = []  # List: Storage for individual expense amounts
        user_expense_total = 0  # Float: Running total initialised to zero

        # Filename Construction: Build user-specific expense file name
        filename = self.username + "_expense.csv"  # String: User's expense data file

        # File Availability Check: Verify user has expense data
        if os.path.exists(filename):  # Boolean: Check if expense file exists
            # File Access: Open expense CSV file for reading
            with open(filename, "r", newline='') as f:  # File object: Expense data file
                reader = csv.reader(f)  # CSV reader: Handle comma-separated values
                row_count = 0  # Integer: Row position tracker

                # Data Processing: Read each expense record from file
                for row in reader:  # List: Individual expense record
                    row_count += 1  # Arithmetic: Increment row position

                    # Header Exclusion: Skip first row with column headers
                    if row_count == 1:  # Integer comparison: Identify header row
                        continue  # Control flow: Skip header row processing

                    # Column Validation: Ensure row has required data columns
                    if len(row) >= 4:  # Integer comparison: Minimum column check
                        amount = row[3]  # String: Amount value from fourth column
                        # Data Conversion: Convert string amount to float and add to list
                        user_expense_total_list.append(float(amount))  # Type conversion: String to float
        else:
            # No Data Handling: Handle case where no expense file exists
            amount = 0  # Integer: Default amount for missing file
            # List Addition: Add zero value for consistent calculation
            user_expense_total_list.append(float(amount))  # Type conversion: Integer to float

        # Total Calculation: Sum all individual expense amounts
        for amount in user_expense_total_list:  # Float: Individual expense amount
            user_expense_total += amount  # Arithmetic: Add to running expense total

        # Result Assignment: Store final expense total in instance variable
        self.expensetotal = user_expense_total  # Float: Complete expense total

    def home_income(self):  # Method: Show the 10 most recent income records on a dedicated page
        """
        Method to create and display the recent income records page.

        This method handles income display page creation by:
        1. Setting up page tracking and clearing previous content
        2. Creating the main frame and heading for income display
        3. Setting up a scrollable canvas for income records
        4. Loading user income data and filtering to 10 most recent
        5. Creating interactive rows with edit and delete buttons
        6. Applying theme styling to all elements

        The method uses GUI layout, data filtering, and widget creation
        to provide a comprehensive recent income viewing experience.
        """
        # Page Management: Set current page identifier for navigation tracking
        self.current_page_name = 'home_income'  # String: Page name for internal navigation system

        # Screen Preparation: Clear existing content and update interface
        self.clear_screen()  # Method call: Remove all previous widgets from display
        self.root.update_idletasks()  # GUI update: Process any pending window operations

        # Navigation Setup: Create sidebar menu for page navigation
        self.sidebar_generation()  # Method call: Build navigation menu interface

        # Main Container: Create frame to hold all income display elements
        self.show_income_frame = tk.Frame(self.root, bg="#02066F", width=1789, height=1080)

        # Theme Application: Apply conditional background styling based on user preference
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.show_income_frame.config(bg="#000000")  # Hex colour: Dark mode background
        else:
            self.show_income_frame.config(bg="#02066F")  # Hex colour: Light mode background

        # Frame Positioning: Place main frame next to sidebar
        self.show_income_frame.place(x=131, y=0, anchor='nw')
        # Widget Registration: Add frame to theme management system
        self.add_widget('bluebg', 'frames', self.show_income_frame)

        # Layout Control: Prevent frame from resizing based on content
        self.show_income_frame.pack_propagate(False)  # Boolean: Disable pack-based resizing
        self.show_income_frame.grid_propagate(False)  # Boolean: Disable grid-based resizing

        # Page Heading: Create large styled title for income page
        self.show_income_heading = tk.Label(self.show_income_frame, text="Income",
                                            font=("Arial", 50, "bold", "underline"),
                                            bg="#02066F", fg="white")
        # Heading Positioning: Centre horizontally at top of frame
        self.show_income_heading.place(relx=0.5, y=50, anchor='center')
        # Theme Management: Register heading for colour updates
        self.add_widget('bluebg', 'labels', self.show_income_heading)

        # Content Canvas: Create scrollable area for income records display
        self.show_income_content = tk.Canvas(self.show_income_frame, bg="#02066F")
        # Canvas Positioning: Place below heading with specific dimensions
        self.show_income_content.place(x=2, y=100, anchor='nw', width=1786, height=980)
        # Widget Registration: Add canvas to theme system
        self.add_widget('bluebg', 'canvases', self.show_income_content)

        # Canvas Layout Control: Prevent canvas from changing size
        self.show_income_content.pack_propagate(False)  # Boolean: Disable pack resizing
        self.show_income_content.grid_propagate(False)  # Boolean: Disable grid resizing

        # Data Initialisation: Create storage for user income records
        self.user_income_list = []  # List: Storage for all user income records

        # Data Loading: Get all income records from user's file
        self.get_user_income()  # Method call: Load income data from CSV file

        # Data Filtering: Get only the 10 most recent income records
        # Array slicing: Take last 10 items from income list
        self.user_income_list_10 = self.user_income_list[-10:]

        # Data Ordering: Reverse list to show newest records first
        self.user_income_list_10.reverse()  # List method: Reverse order for chronological display

        # Record Display: Create interactive rows for each recent income record
        for id, record in enumerate(self.user_income_list_10):  # Enumeration: Index and record data
            # Row Container: Create frame for individual income record display
            row_frame = tk.Frame(self.show_income_content, bg="#b0b1cb", bd=1, relief="groove")
            # Frame Layout: Pack frame to fill horizontal space with padding
            row_frame.pack(fill="x", padx=6, pady=5)

            # Information Display: Create formatted text showing income record details
            # String formatting: Combine all record fields with separators
            info_text = f"{record.get('DOP', '')} | {record.get('Personnel', '')} | ${record.get('Amount', '')} | {record.get('Description', '')}"

            # Record Label: Create label displaying formatted income information
            tk.Label(row_frame, text=info_text, bg="#b0b1cb", font=("Arial", 20),
                     anchor="w").pack(side="left", padx=10, expand=True, fill="x")

            # Edit Button: Create button to modify income record
            # Lambda function: Anonymous function with closure over record index
            tk.Button(row_frame, image=self.edit_logo, text="Edit",
                      command=lambda i=id: self.edit_home_income(i, row_frame),
                      relief="flat", bg="#b0b1cb", cursor="hand2").pack(side="right", padx=10)#v1.9 changes added in cursor change

            # Delete Button: Create button to remove income record
            # Event binding: Lambda function with record index parameter
            tk.Button(row_frame, image=self.delete_logo, text="Delete",
                      command=lambda i=id: self.delete_home_income(i, row_frame),
                      relief="flat", bg="#b0b1cb", cursor="hand2").pack(side="right", padx=5)#v1.9 changes added in cursor change

        # Final Setup: Update interface and apply theme styling
        self.root.update_idletasks()  # GUI update: Process all widget creation
        self.apply_theme()  # Method call: Apply current theme colours to all widgets

    def edit_home_income(self, record_id, details_frame):  # Method: Create income record editing interface
        """
        Method to create and manage income record editing popup window.

        This method handles income editing by:
        1. Retrieving the specific record to edit from filtered list
        2. Creating modal popup window with appropriate styling
        3. Generating input fields for all income record fields
        4. Implementing comprehensive data validation
        5. Providing save/cancel functionality with keyboard shortcuts
        6. Refreshing parent page after successful edit

        Parameters:
        - record_id (int): Index of record in the 10-item display list
        - details_frame: Parent frame containing the record display

        The method uses popup windows, form validation, and data persistence
        to provide secure income record modification capabilities.
        """
        # Record Retrieval: Get specific income record from filtered display list
        record = self.user_income_list_10[record_id]  # Dictionary: Target income record data

        # Edit Window Creation: Create modal popup for editing interface
        edit_popup = tk.Toplevel(self.root)  # Toplevel widget: Independent edit window
        edit_popup.title("Edit Income Record")  # String: Descriptive window title
        edit_popup.geometry("900x400")  # String: Fixed window dimensions #Added Extra width to implement v2.0 changes - Description limitation of 50 characters allow the user to see all of the input they wish to add
        edit_popup.resizable(False, False)  # Boolean tuple: Disable window resizing
        edit_popup.grab_set()  # Modal behaviour: Capture focus for editing

        # Theme Configuration: Apply conditional background styling
        if self.dark_mode:  # Boolean: Dark theme preference check
            edit_popup.configure(bg="#000000")  # Hex colour: Dark mode background
            bg_color = "#000000"  # String: Background colour variable for labels
        else:
            edit_popup.configure(bg="#02066F")  # Hex colour: Light mode background
            bg_color = "#02066F"  # String: Consistent colour reference

        # Field Definition: Define income record fields for dynamic form creation
        fields = ["DOP", "Personnel", "Amount", "Description"]  # List: Field names for income records
        self.edited_entries_income = {}  # Dictionary: Storage for entry widget references

        # Dynamic Form Creation: Generate labels and entry fields for each record field
        for i, key in enumerate(fields):  # Enumeration: Index and field name iteration
            # Label Configuration: Use field key for display text
            label_text = key  # String: Field identifier for user display

            # Label Widget: Create descriptive label for each input field
            self.home_lbl = tk.Label(edit_popup, text=label_text + ":", bg=bg_color, font=("Arial", 16))
            # Label positioning: Right-aligned with calculated vertical spacing
            # Mathematical calculation: Base position plus index-based offset
            self.home_lbl.place(relx=0.13, y=30 + i * 55, anchor='e')
            # Theme registration: Add label to styling system
            self.add_widget('bluebg', 'labels', self.home_lbl)

            # Entry Field: Create input widget for data modification
            self.home_entry = tk.Entry(edit_popup, font=("Arial", 16), width=63) # v2.0 Changes: added extra width to allow users to enter their description or any otehr values to their fullest
            # Data pre-population: Insert existing record data for editing
            # Type conversion: Ensure string format for entry widget compatibility
            self.home_entry.insert(0, str(record.get(key, "")))
            # Entry positioning: Left-aligned adjacent to corresponding label
            self.home_entry.place(relx=0.14, y=30 + i * 55, anchor='w')
            # Widget storage: Store entry reference for validation and saving
            self.edited_entries_income[key] = self.home_entry

        # Nested Validation Function: Define save functionality with comprehensive input validation
        def save_edit():  # Nested function: Validate inputs and save changes
            """
            Nested function to validate inputs and save income record changes.

            This function performs extensive validation including:
            - Date format validation and range checking
            - Amount format validation with decimal place limits
            - Error handling with user-friendly message boxes
            - Data persistence and interface refresh
            """
            # Date Input Validation: Retrieve and validate date of payment
            DOP = self.edited_entries_income["DOP"].get()  # String: Date input from entry widget
            try:
                # Date Format Parsing: Convert string to datetime for validation
                # Strict format requirement: DD/MM/YYYY pattern enforcement
                entered_date = datetime.strptime(DOP, "%d/%m/%Y")  # Datetime: Parsed date object

                # Future Date Validation: Prevent future date entries
                if entered_date > datetime.today():  # Boolean: Future date check
                    raise ValueError("Date in future")  # Exception: Invalid future date
                # Historical Boundary: Ensure reasonable date range
                elif entered_date.year < 1950:  # Integer: Year boundary validation
                    raise ValueError("Year too early")  # Exception: Date too historical

            # Date Error Handling: Manage parsing and validation exceptions
            except Exception:
                # User Error Message: Comprehensive date validation requirements
                messagebox.showerror(title="Error",
                                     message="Date must be in DD/MM/YYYY format, not in the future and after 1950",
                                     parent=edit_popup)
                return  # Function termination: Prevent saving with invalid date

            # v1.4 Changes

            Personnel = self.edited_entries_income["Personnel"].get()  # String: Personnel name from entry
            try:
                if len(Personnel) > 30:  # Boolean: Personnel length validation
                    raise ValueError("Personnel too long")  # Exception: Exceeds maximum
            except Exception:  # Personnel Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Personnel must be less than 30 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Amount Input Validation: Retrieve and validate income amount
            Amount = self.edited_entries_income["Amount"].get()  # String: Amount from entry field
            try:
                if '+' in Amount:  # Check fo symbols #v1.7
                    raise ValueError("Symbols")  # Exception: No symbolsamount - #v1.7
                # Numeric Conversion: Parse string to float for numerical validation
                amount_value = float(Amount)  # Float: Numeric representation of expense amount

                if amount_value < 0:  # Numeric comparison: Negative amount validation - #v1.7
                    raise ValueError("Negative amount")  # Exception: Invalid negative amount - #v1.7
                if amount_value == 0:  # Numeric comparison: Zero amount validation #v1.7
                    raise ValueError("Zero amount")  # Exception: Invalid zero amount - #v1.7

                # Maximum Value Check: Enforce upper limit constraint
                if amount_value >= 10000000:  # Numeric comparison: Limit validation
                    raise ValueError("Amount too large")  # Exception: Exceeds maximum

                # Decimal Precision Validation: Check decimal place formatting
                parts = Amount.split('.')  # List: Amount components split by decimal
                # Precision Check: Ensure maximum two decimal places
                if len(parts) == 2 and len(parts[1]) > 2:  # Boolean: Decimal places validation
                    raise ValueError("Too many decimal places")  # Exception: Excessive precision
                # Format Integrity: Ensure single decimal point
                if len(parts) > 2:  # Integer: Multiple decimal points check
                    raise ValueError("Invalid number format")  # Exception: Format error

            # Amount Error Handling: Manage numeric validation exceptions
            except ValueError:
                # Detailed Error Message: Comprehensive amount requirements
                messagebox.showerror(title="Error",
                                     message="Amount must be a valid number less than 10,000,000 and up to 2 decimal places",
                                     parent=edit_popup)
                return  # Early return: Prevent saving with invalid amount

            # v2.0 changes: Add in description character limitations
            Description = self.edited_entries_income["Description"].get()  # String: Description from entry field
            try:
                if len(Description) > 50:  # Boolean: Description length validation
                    raise ValueError("Description too long")  # Exception: Exceeds maximum
            except Exception:  # Description Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Description must be less than 50 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Record Update: Apply validated changes to income record
            for key in fields:  # Field iteration: Process each input field
                # Data modification: Update record dictionary with validated input
                record[key] = self.edited_entries_income[key].get()  # String: Updated field value

            # Data Persistence: Save modified income data to storage
            self.save_home_income()  # Method call: Write changes to CSV file

            # Window Cleanup: Close editing popup
            edit_popup.destroy()  # Widget destruction: Remove edit window

            # Interface Refresh: Update parent page to show changes
            self.refresh_page()  # Method call: Reload current page content

            # Success Notification: Inform user of successful update
            messagebox.showinfo("Saved", "Income record updated!", parent=self.root)  # User feedback

        # Save Control: Create save button with validation command
        self.save_income_edit_button = tk.Button(edit_popup, image=self.checked_logo, text="Save",
                                                 font=("Arial", 14), compound="top",
                                                 command=save_edit, relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Save positioning: Left side of button area
        self.save_income_edit_button.place(relx=0.25, y=310, anchor="center")
        # Theme integration: Register save button for styling
        self.add_widget('bluebg', 'buttons', self.save_income_edit_button)

        # Keyboard Shortcut: Configure Enter key for save functionality
        edit_popup.unbind('<Return>')  # Event cleanup: Remove existing Return bindings
        # Event binding: Lambda expression for Enter key save trigger
        edit_popup.bind('<Return>', lambda event: self.save_income_edit_button.invoke())

        # Cancel Control: Create cancel button for discarding changes
        self.cancel_income_edit_button = tk.Button(edit_popup, image=self.cross_logo, text="Cancel",
                                                   font=("Arial", 14), compound="top",
                                                   command=edit_popup.destroy, relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Cancel positioning: Right side of button area
        self.cancel_income_edit_button.place(relx=0.75, y=310, anchor="center")
        # Theme integration: Register cancel button for styling
        self.add_widget('bluebg', 'buttons', self.cancel_income_edit_button)

        # Visual finalisation: Apply theme styling to all popup elements
        self.apply_theme()  # Method call: Complete theme application

    def save_home_income(self):  # Method: Save all income records to user's CSV file
        """
        Method to save all user income data to CSV file.

        This method handles income data persistence by:
        1. Creating user-specific filename
        2. Opening CSV file in write mode
        3. Writing header row with column names
        4. Writing all income records with safe data access

        The method uses file I/O operations and CSV formatting
        to store income data permanently.
        """
        # Filename Creation: Build user-specific income filename
        filename = self.username + "_income.csv"  # String: User's income data file

        # File Writing: Open CSV file and write all income data
        with open(filename, "w", newline="") as f:  # File object: CSV file for writing
            # CSV Writer: Create writer object for structured data formatting
            writer = csv.writer(f)  # CSV writer: Handles comma-separated value formatting

            # Header Writing: Write column names as first row
            writer.writerow(["DOP", "Personnel", "Amount", "Description"])  # List: Column headers

            # Data Writing: Process each income record in user's complete list
            for record in self.user_income_list:  # Dictionary: Individual income record
                # Row Writing: Write each field using safe dictionary access
                writer.writerow([
                    record.get("DOP", ""),  # String: Date of payment or empty
                    record.get("Personnel", ""),  # String: Personnel details or empty
                    record.get("Amount", ""),  # String: Income amount or empty
                    record.get("Description", "")  # String: Income description or empty
                ])

    def delete_home_income(self, record_id, record_frame):  # Method: Remove income record with user confirmation
        """
        Method to delete an income record with user confirmation.

        This method handles record deletion by:
        1. Showing confirmation dialogue to user
        2. Calculating actual record position in full list
        3. Removing record from complete income list
        4. Saving updated data to file
        5. Refreshing page display and showing success message

        Parameters:
        - record_id (int): Index in the 10-item display list
        - record_frame: GUI frame containing the record display

        The method uses index calculation, data manipulation, and user feedback
        to provide safe record deletion functionality.
        """
        # User Confirmation: Display yes/no dialogue for deletion verification
        # Boolean return: True if user confirms, False if cancelled
        delete_record = messagebox.askyesno(title='Delete Record',
                                            message='Are you sure you want to delete this record?', parent=self.root)

        # Confirmation Processing: Execute deletion if user confirms
        if delete_record:  # Boolean: User confirmation check
            # Index Calculation: Convert display list index to actual list position
            # Mathematical calculation: Total records minus 1 minus display index
            # This accounts for reversed order in display list
            actual_index = len(self.user_income_list) - 1 - record_id  # Integer: Real index position

            # Data Removal: Delete income record from complete list
            del self.user_income_list[actual_index]  # Array operation: Remove record at calculated index

            # Data Persistence: Save updated income list without deleted record
            self.save_home_income()  # Method call: Write changes to CSV file

            # Interface Update: Refresh page to show deletion result
            self.refresh_page()  # Method call: Reload current page content

            # Success Feedback: Notify user of successful deletion
            messagebox.showinfo("Deleted", "Income record deleted!", parent=self.root)  # User notification
        else:
            # Cancellation Handling: Exit function if user cancels deletion
            return  # Early return: No action taken when deletion cancelled

    def get_user_income(self):  # Method: Load all income records from user's CSV file
        """
        Method to load user's income data from CSV file into memory.

        This method handles income data loading by:
        1. Processing GUI updates and creating filename
        2. Checking if user's income file exists
        3. Reading CSV file row by row
        4. Extracting income record fields from each row
        5. Building structured dictionary for each record
        6. Adding all records to user income list

        The method uses file operations, data parsing, and list management
        to load income data for display and manipulation.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Filename Construction: Build user-specific income filename
        filename = self.username + "_income.csv"  # String: User's income data file

        # File Existence Check: Verify user has income data file
        if os.path.exists(filename):  # Boolean: Check if income file exists
            # File Reading: Open income CSV file for data processing
            with open(filename, "r", newline='') as f:  # File object: Income data file
                # CSV Reader: Create reader for structured data parsing
                reader = csv.reader(f)  # CSV reader: Handle comma-separated values
                row_count = 0  # Integer: Track current row number for header skipping

                # Row Processing: Read each income record from file
                for row in reader:  # List: Individual income record from CSV
                    row_count += 1  # Arithmetic: Increment row position counter

                    # Header Skip: Skip first row containing column names
                    if row_count == 1:  # Integer comparison: Identify header row
                        continue  # Control flow: Skip header processing

                    # Data Validation: Ensure row has sufficient columns for complete record
                    if len(row) >= 4:  # Integer comparison: Minimum column requirement check
                        # Field Extraction: Parse individual income record components
                        date = row[0]  # String: Date of payment from first column
                        personnel = row[1]  # String: Personnel information from second column
                        amount = row[2]  # String: Income amount from third column
                        description = row[3]  # String: Income description from fourth column

                        # Record Creation: Build structured dictionary for income record
                        # Using key-value pairs for organised data storage
                        self.user_income_list.append({
                            "DOP": date,  # Dictionary field: Date of payment
                            "Personnel": personnel,  # Dictionary field: Personnel details
                            "Amount": amount,  # Dictionary field: Income amount
                            "Description": description  # Dictionary field: Income description
                        })

    def home_expense(self):  # Method: Show the 10 most recent expense records on a dedicated page
        """
        Method to create and display the recent expense records page.

        This method handles expense display page creation by:
        1. Setting up page tracking and clearing previous content
        2. Creating the main frame and heading for expense display
        3. Setting up a scrollable canvas for expense records
        4. Loading user expense data and filtering to 10 most recent
        5. Creating interactive rows with edit and delete buttons
        6. Applying theme styling to all elements

        The method uses GUI layout, data filtering, and widget creation
        to provide a comprehensive recent expense viewing experience.
        """
        # Page Management: Set current page identifier for navigation tracking
        self.current_page_name = 'home_expense'  # String: Page name for internal navigation system

        # Screen Preparation: Clear existing content and update interface
        self.clear_screen()  # Method call: Remove all previous widgets from display
        self.root.update_idletasks()  # GUI update: Process any pending window operations

        # Navigation Setup: Create sidebar menu for page navigation
        self.sidebar_generation()  # Method call: Build navigation menu interface

        # Main Container: Create frame to hold all expense display elements
        self.show_expense_frame = tk.Frame(self.root, bg="#02066F", width=1789, height=1080)

        # Theme Application: Apply conditional background styling based on user preference
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.show_expense_frame.config(bg="#000000")  # Hex colour: Dark mode background
        else:
            self.show_expense_frame.config(bg="#02066F")  # Hex colour: Light mode background

        # Frame Positioning: Place main frame next to sidebar
        self.show_expense_frame.place(x=131, y=0, anchor='nw')
        # Widget Registration: Add frame to theme management system
        self.add_widget('bluebg', 'frames', self.show_expense_frame)

        # Layout Control: Prevent frame from resizing based on content
        self.show_expense_frame.pack_propagate(False)  # Boolean: Disable pack-based resizing
        self.show_expense_frame.grid_propagate(False)  # Boolean: Disable grid-based resizing

        # Page Heading: Create large styled title for expense page
        self.show_expense_heading = tk.Label(self.show_expense_frame, text="Expense",
                                             font=("Arial", 50, "bold", "underline"),
                                             bg="#02066F", fg="white")
        # Heading Positioning: Centre horizontally at top of frame
        self.show_expense_heading.place(relx=0.5, y=50, anchor='center')
        # Theme Management: Register heading for colour updates
        self.add_widget('bluebg', 'labels', self.show_expense_heading)

        # Content Canvas: Create scrollable area for expense records display
        self.show_expense_content = tk.Canvas(self.show_expense_frame, bg="#02066F")
        # Canvas Positioning: Place below heading with specific dimensions
        self.show_expense_content.place(x=2, y=100, anchor='nw', width=1786, height=980)
        # Widget Registration: Add canvas to theme system
        self.add_widget('bluebg', 'canvases', self.show_expense_content)

        # Canvas Layout Control: Prevent canvas from changing size
        self.show_expense_content.pack_propagate(False)  # Boolean: Disable pack resizing
        self.show_expense_content.grid_propagate(False)  # Boolean: Disable grid resizing

        # Data Initialisation: Create storage for user expense records
        self.user_expense_list = []  # List: Storage for all user expense records

        # Data Loading: Get all expense records from user's file
        self.get_user_expense()  # Method call: Load expense data from CSV file

        # Data Filtering: Get only the 10 most recent expense records
        # Array slicing: Take last 10 items from expense list
        self.user_expense_list_10 = self.user_expense_list[-10:]

        # Data Ordering: Reverse list to show newest records first
        self.user_expense_list_10.reverse()  # List method: Reverse order for chronological display

        # Record Display: Create interactive rows for each recent expense record
        for id, record in enumerate(self.user_expense_list_10):  # Enumeration: Index and record data
            # Row Container: Create frame for individual expense record display
            row_frame = tk.Frame(self.show_expense_content, bg="#b0b1cb", bd=1, relief="groove")
            # Frame Layout: Pack frame to fill horizontal space with padding
            row_frame.pack(fill="x", padx=6, pady=5)

            # Information Display: Create formatted text showing expense record details
            # String formatting: Combine all record fields with separators
            info_text = f"{record.get('Receipt #', '')} | {record.get('DOP', '')} | {record.get('Personnel', '')} | ${record.get('Amount', '')} | {record.get('Description', '')}"

            # Record Label: Create label displaying formatted expense information
            tk.Label(row_frame, text=info_text, bg="#b0b1cb", font=("Arial", 20),
                     anchor="w").pack(side="left", padx=10, expand=True, fill="x")

            # Edit Button: Create button to modify expense record
            # Lambda function: Anonymous function with closure over record index
            tk.Button(row_frame, image=self.edit_logo, text="Edit",
                      command=lambda i=id: self.edit_home_expense(i, row_frame),
                      relief="flat", bg="#b0b1cb", cursor="hand2").pack(side="right", padx=10)#v1.9 changes added in cursor change

            # Delete Button: Create button to remove expense record
            # Event binding: Lambda function with record index parameter
            tk.Button(row_frame, image=self.delete_logo, text="Delete",
                      command=lambda i=id: self.delete_home_expense(i, row_frame),
                      relief="flat", bg="#b0b1cb", cursor="hand2").pack(side="right", padx=5)#v1.9 changes added in cursor change

        # Final Setup: Update interface and apply theme styling
        self.root.update_idletasks()  # GUI update: Process all widget creation
        self.apply_theme()  # Method call: Apply current theme colours to all widgets

    def get_user_expense(self):  # Method: Load all expense records from user's CSV file
        """
        Method to load user's expense data from CSV file into memory.

        This method handles expense data loading by:
        1. Processing GUI updates and creating filename
        2. Checking if user's expense file exists
        3. Reading CSV file row by row
        4. Extracting expense record fields from each row
        5. Building structured dictionary for each record
        6. Adding all records to user expense list

        The method uses file operations, data parsing, and list management
        to load expense data for display and manipulation.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Filename Construction: Build user-specific expense filename
        filename = self.username + "_expense.csv"  # String: User's expense data file

        # File Existence Check: Verify user has expense data file
        if os.path.exists(filename):  # Boolean: Check if expense file exists
            # File Reading: Open expense CSV file for data processing
            with open(filename, "r", newline='') as f:  # File object: Expense data file
                # CSV Reader: Create reader for structured data parsing
                reader = csv.reader(f)  # CSV reader: Handle comma-separated values
                row_count = 0  # Integer: Track current row number for header skipping

                # Row Processing: Read each expense record from file
                for row in reader:  # List: Individual expense record from CSV
                    row_count += 1  # Arithmetic: Increment row position counter

                    # Header Skip: Skip first row containing column names
                    if row_count == 1:  # Integer comparison: Identify header row
                        continue  # Control flow: Skip header processing

                    # Data Validation: Ensure row has sufficient columns for complete record
                    if len(row) >= 4:  # Integer comparison: Minimum column requirement check
                        # Field Extraction: Parse individual expense record components
                        receipt = row[0]  # String: Receipt number from first column
                        date = row[1]  # String: Date of purchase from second column
                        personnel = row[2]  # String: Personnel information from third column
                        amount = row[3]  # String: Expense amount from fourth column
                        description = row[4]  # String: Expense description from fifth column

                        # Record Creation: Build structured dictionary for expense record
                        # Using key-value pairs for organised data storage
                        self.user_expense_list.append({
                            "Receipt #": receipt,  # Dictionary field: Receipt identifier
                            "DOP": date,  # Dictionary field: Date of purchase
                            "Personnel": personnel,  # Dictionary field: Personnel details
                            "Amount": amount,  # Dictionary field: Expense amount
                            "Description": description  # Dictionary field: Expense description
                        })

    def edit_home_expense(self, record_id, details_frame):  # Method: Create expense record editing interface
        """
        Method to create and manage expense record editing popup window.

        This method handles expense editing by:
        1. Retrieving the specific record to edit from filtered list
        2. Creating modal popup window with appropriate styling
        3. Generating input fields for all expense record fields
        4. Implementing comprehensive data validation for receipts, dates, and amounts
        5. Providing save/cancel functionality with keyboard shortcuts
        6. Refreshing parent page after successful edit

        Parameters:
        - record_id (int): Index of record in the 10-item display list
        - details_frame: Parent frame containing the record display

        The method uses popup windows, form validation, and data persistence
        to provide secure expense record modification capabilities.
        """
        # Record Retrieval: Get specific expense record from filtered display list
        record = self.user_expense_list_10[record_id]  # Dictionary: Target expense record data

        # Edit Window Creation: Create modal popup for editing interface
        edit_popup = tk.Toplevel(self.root)  # Toplevel widget: Independent edit window
        edit_popup.title("Edit Expense Record")  # String: Descriptive window title
        edit_popup.geometry("900x450")  # String: Fixed window dimensions (taller than income for receipt field) v2.0 changes - Description limitation of 50 characters allow the user to see all of the input they wish to add
        edit_popup.resizable(False, False)  # Boolean tuple: Disable window resizing
        edit_popup.grab_set()  # Modal behaviour: Capture focus for editing

        # Theme Configuration: Apply conditional background styling
        if self.dark_mode:  # Boolean: Dark theme preference check
            edit_popup.configure(bg="#000000")  # Hex colour: Dark mode background
            bg_color = "#000000"  # String: Background colour variable for labels
        else:
            edit_popup.configure(bg="#02066F")  # Hex colour: Light mode background
            bg_color = "#02066F"  # String: Consistent colour reference

        # Field Definition: Define expense record fields for dynamic form creation
        fields = ["Receipt #", "DOP", "Personnel", "Amount", "Description"]  # List: Field names for expense records
        self.edited_entries_expense = {}  # Dictionary: Storage for entry widget references

        # Dynamic Form Creation: Generate labels and entry fields for each record field
        for i, key in enumerate(fields):  # Enumeration: Index and field name iteration
            # Label Configuration: Use field key for display text
            label_text = key  # String: Field identifier for user display

            # Label Widget: Create descriptive label for each input field
            self.home_label = tk.Label(edit_popup, text=label_text + ":", bg=bg_color, font=("Arial", 16))
            # Label positioning: Right-aligned with calculated vertical spacing
            # Mathematical calculation: Base position plus index-based offset
            self.home_label.place(relx=0.13, y=30 + i * 55, anchor='e')
            # Theme registration: Add label to styling system
            self.add_widget('bluebg', 'labels', self.home_label)

            # Entry Field: Create input widget for data modification
            self.home_entry_expense = tk.Entry(edit_popup, font=("Arial", 16), width=63) # v2.0 Changes: added extra width to allow users to enter their description or any otehr values to their fullest
            # Data pre-population: Insert existing record data for editing
            # Type conversion: Ensure string format for entry widget compatibility
            self.home_entry_expense.insert(0, str(record.get(key, "")))
            # Entry positioning: Left-aligned adjacent to corresponding label
            self.home_entry_expense.place(relx=0.14, y=30 + i * 55, anchor='w')
            # Widget storage: Store entry reference for validation and saving
            self.edited_entries_expense[key] = self.home_entry_expense

        # Nested Validation Function: Define save functionality with comprehensive input validation
        def save_edit():  # Nested function: Validate inputs and save changes
            """
            Nested function to validate inputs and save expense record changes.

            This function performs extensive validation including:
            - Receipt number format and length validation
            - Date format validation and range checking
            - Amount format validation with decimal place limits
            - Error handling with user-friendly message boxes
            - Data persistence and interface refresh
            """
            # Receipt Number Validation: Retrieve and validate receipt number format
            receipt = self.edited_entries_expense["Receipt #"].get()  # String: Receipt number from entry
            try:
                # Receipt Format Check: Validate digit format and length constraints
                # Boolean logic: Check if all characters are digits AND length is within range
                if receipt != "":  # Boolean: Check if receipt field is empty # v1.8 changes: Make sure the receipt field is not empty before actually checking if it is valid
                    if not (receipt.isdigit() and 5 <= len(receipt) <= 12):
                        # Receipt Error: Display specific validation message for receipt format
                        messagebox.showerror(title="Error",
                                             message="Receipt number must be 5 to 12 digits long",
                                             parent=edit_popup)
                        return  # Early return: Exit method without saving if receipt invalid

            # Receipt Error Handling: Catch validation errors and display user message
            except Exception:
                # User feedback: Display error dialogue with specific validation message
                messagebox.showerror(title="Error", message="Receipt must be a number between 5 and 12 digits",
                                     parent=edit_popup)
                return  # Early return: Exit function without saving

            # Date Validation: Retrieve and validate date of purchase input
            DOP = self.edited_entries_expense["DOP"].get()  # String: Date input from entry widget
            try:
                # Date Format Parsing: Convert string to datetime for validation
                # Strict format requirement: DD/MM/YYYY pattern enforcement
                entered_date = datetime.strptime(DOP, "%d/%m/%Y")  # Datetime: Parsed date object

                # Future Date Validation: Prevent future date entries
                if entered_date > datetime.today():  # Boolean: Future date check
                    raise ValueError("Date in future")  # Exception: Invalid future date
                # Historical Boundary: Ensure reasonable date range
                elif entered_date.year < 1950:  # Integer: Year boundary validation
                    raise ValueError("Year too early")  # Exception: Date too historical

            # Date Error Handling: Manage parsing and validation exceptions
            except Exception:
                # User error message: Comprehensive date validation requirements
                messagebox.showerror(title="Error",
                                     message="Date must be in DD/MM/YYYY format, not in the future and after 1950",
                                     parent=edit_popup)
                return  # Function termination: Prevent saving with invalid date

            # v1.4 Changes

            # Personnel Input Validation: Retrieve and validate personnel name
            Personnel = self.edited_entries_expense["Personnel"].get()  # String: Personnel name from entry
            try:
                if len(Personnel) > 30:  # Boolean: Personnel length validation
                    raise ValueError("Personnel too long")  # Exception: Exceeds maximum
            except Exception:  # Personnel Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Personnel must be less than 30 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Amount Input Validation: Retrieve and validate expense amount
            Amount = self.edited_entries_expense["Amount"].get()  # String: Amount from entry field
            try:
                if '+' in Amount:  # Check fo symbols #v1.7
                    raise ValueError("Symbols")  # Exception: No symbolsamount - #v1.7
                # Numeric Conversion: Parse string to float for numerical validation
                amount_value = float(Amount)  # Float: Numeric representation of expense amount

                if amount_value < 0:  # Numeric comparison: Negative amount validation - #v1.7
                    raise ValueError("Negative amount")  # Exception: Invalid negative amount - #v1.7
                if amount_value == 0:  # Numeric comparison: Zero amount validation #v1.7
                    raise ValueError("Zero amount")  # Exception: Invalid zero amount - #v1.7

                # Maximum Value Check: Enforce upper limit constraint
                if amount_value >= 10000000:  # Numeric comparison: Limit validation
                    raise ValueError("Amount too large")  # Exception: Exceeds maximum

                # Decimal Precision Validation: Check decimal place formatting
                parts = Amount.split('.')  # List: Amount components split by decimal point
                # Precision Check: Ensure maximum two decimal places
                if len(parts) == 2 and len(parts[1]) > 2:  # Boolean: Decimal places validation
                    raise ValueError("Too many decimal places")  # Exception: Excessive precision
                # Format Integrity: Ensure single decimal point
                if len(parts) > 2:  # Integer: Multiple decimal points check
                    raise ValueError("Invalid number format")  # Exception: Format error

            # Amount Error Handling: Manage numeric validation exceptions
            except ValueError:
                # Detailed error message: Comprehensive amount requirements
                messagebox.showerror(title="Error",
                                     message="Amount must be a valid number less than 10,000,000 and up to 2 decimal places",
                                     parent=edit_popup)
                return  # Early return: Prevent saving with invalid amount

            # v2.0 changes: Add in description character limitations
            Description = self.edited_entries_expense["Description"].get()  # String: Description from entry field
            try:
                if len(Description) > 50:  # Boolean: Description length validation
                    raise ValueError("Description too long")  # Exception: Exceeds maximum
            except Exception:  # Description Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Description must be less than 50 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Record Update: Apply validated changes to expense record
            for key in fields:  # Field iteration: Process each input field
                # Data modification: Update record dictionary with validated input
                record[key] = self.edited_entries_expense[key].get()  # String: Updated field value

            # Data Persistence: Save modified expense data to storage
            self.save_home_expense()  # Method call: Write changes to CSV file

            # Window Cleanup: Close editing popup
            edit_popup.destroy()  # Widget destruction: Remove edit window

            # Interface Refresh: Update parent page to show changes
            self.refresh_page()  # Method call: Reload current page content

            # Success Notification: Inform user of successful update
            messagebox.showinfo("Saved", "Expense record updated!", parent=self.root)  # User feedback

        # Save Control: Create save button with validation command
        self.save_expense_edit_button = tk.Button(edit_popup, image=self.checked_logo, text="Save",
                                                  font=("Arial", 14), compound="top",
                                                  command=save_edit, relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Save positioning: Left side of button area (adjusted for taller window)
        self.save_expense_edit_button.place(relx=0.25, y=350, anchor="center")
        # Theme integration: Register save button for styling
        self.add_widget('bluebg', 'buttons', self.save_expense_edit_button)

        # Keyboard Shortcut: Configure Enter key for save functionality
        edit_popup.unbind('<Return>')  # Event cleanup: Remove existing Return bindings
        # Event binding: Lambda expression for Enter key save trigger
        edit_popup.bind('<Return>', lambda event: self.save_expense_edit_button.invoke())

        # Cancel Control: Create cancel button for discarding changes
        self.cancel_expense_edit_button = tk.Button(edit_popup, image=self.cross_logo, text="Cancel",
                                                    font=("Arial", 14), compound="top",
                                                    command=edit_popup.destroy, relief="flat", cursor="hand2") #v1.9 changes added in cursor change
        # Cancel positioning: Right side of button area
        self.cancel_expense_edit_button.place(relx=0.75, y=350, anchor="center")
        # Theme integration: Register cancel button for styling
        self.add_widget('bluebg', 'buttons', self.cancel_expense_edit_button)

        # Visual finalisation: Apply theme styling to all popup elements
        self.apply_theme()  # Method call: Complete theme application

    def save_home_expense(self):  # Method: Save all expense records to user's CSV file
        """
        Method to save all user expense data to CSV file.

        This method handles expense data persistence by:
        1. Creating user-specific filename
        2. Opening CSV file in write mode
        3. Writing header row with column names
        4. Writing all expense records in reverse order with safe data access

        The method uses file I/O operations and CSV formatting
        to store expense data permanently with proper ordering.
        """
        # Filename Creation: Build user-specific expense filename
        filename = self.username + "_expense.csv"  # String: User's expense data file

        # File Writing: Open CSV file and write all expense data
        with open(filename, "w", newline="") as f:  # File object: CSV file for writing
            # CSV Writer: Create writer object for structured data formatting
            writer = csv.writer(f)  # CSV writer: Handles comma-separated value formatting

            # Header Writing: Write column names as first row
            writer.writerow(["Receipt #", "DOP", "Personnel", "Amount", "Description"])  # List: Column headers

            # Data Writing: Process each expense record in reverse order
            # Note: Using reversed() to maintain chronological order in file
            for record in reversed(self.user_expense_list):  # Dictionary: Individual expense record (reversed)
                # Row Writing: Write each field using safe dictionary access
                writer.writerow([
                    record.get("Receipt #", ""),  # String: Receipt number or empty
                    record.get("DOP", ""),  # String: Date of purchase or empty
                    record.get("Personnel", ""),  # String: Personnel details or empty
                    record.get("Amount", ""),  # String: Expense amount or empty
                    record.get("Description", "")  # String: Expense description or empty
                ])

    def delete_home_expense(self, record_id, record_frame):  # Method: Remove expense record with user confirmation
        """
        Method to delete an expense record with user confirmation.

        This method handles record deletion by:
        1. Showing confirmation dialogue to user
        2. Calculating actual record position in full list
        3. Removing record from complete expense list
        4. Saving updated data to file
        5. Refreshing page display and showing success message

        Parameters:
        - record_id (int): Index in the 10-item display list
        - record_frame: GUI frame containing the record display

        The method uses index calculation, data manipulation, and user feedback
        to provide safe record deletion functionality.
        """
        # User Confirmation: Display yes/no dialogue for deletion verification
        # Boolean return: True if user confirms, False if cancelled
        delete_record = messagebox.askyesno(title='Delete Record',
                                            message='Are you sure you want to delete this record?', parent=self.root)

        # Confirmation Processing: Execute deletion if user confirms
        if delete_record:  # Boolean: User confirmation check
            # Index Calculation: Convert display list index to actual list position
            # Mathematical calculation: Total records minus 1 minus display index
            # This accounts for reversed order in display list
            actual_index = len(self.user_expense_list) - 1 - record_id  # Integer: Real index position

            # Data Removal: Delete expense record from complete list
            del self.user_expense_list[actual_index]  # Array operation: Remove record at calculated index

            # Data Persistence: Save updated expense list without deleted record
            self.save_home_expense()  # Method call: Write changes to CSV file

            # Interface Update: Refresh page to show deletion result
            self.refresh_page()  # Method call: Reload current page content

            # Success Feedback: Notify user of successful deletion
            messagebox.showinfo("Deleted", "Expense record deleted!", parent=self.root)  # User notification
        else:
            # Cancellation Handling: Exit function if user cancels deletion
            return  # Early return: No action taken when deletion cancelled

    def sidebar_generation(self):  # Method: Create the navigation sidebar with all menu buttons
        """
        Method to create and display the navigation sidebar interface.

        This method handles sidebar creation by:
        1. Processing GUI updates and creating visual separator
        2. Loading all required image assets for buttons
        3. Creating navigation buttons for each main feature
        4. Positioning buttons vertically along the sidebar
        5. Registering all widgets with theme management system

        The method uses GUI layout, image handling, and widget creation
        to provide a comprehensive navigation menu experience.
        """
        # Interface Preparation: Process any pending GUI updates
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Visual Separator: Create vertical line to separate sidebar from main content
        self.sep2 = ttk.Separator(self.root, orient="vertical")  # TTK widget: Vertical separator line
        # Separator Positioning: Place line at edge of sidebar area
        self.sep2.place(x=130, y=0, height=1080)  # Positioning: Full height vertical line
        # Widget Registration: Add separator to theme management
        self.add_widget('bluebg', 'seperators', self.sep2)

        # Image Loading: Load and prepare all button icons
        self.init_logos()  # Method call: Load and resize all image assets

        # Home Button: Create navigation button for main dashboard
        self.home_button = tk.Button(self.root, image=self.home_logo, text="Home",
                                     compound="top", font=("Arial", 15), fg="white",
                                     command=self.main_window, borderwidth=0,
                                     highlightthickness=0, relief="flat",
                                     bg="#02066F", width=120, height=120, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Place at top of sidebar
        self.home_button.place(x=5, y=30)
        # Theme Management: Register button for colour updates
        self.add_widget('bluebg', 'buttons', self.home_button)

        # Search Button: Create navigation button for search functionality
        self.search_button = tk.Button(self.root, image=self.search_logo, text="Search",
                                       compound="top", font=("Arial", 15), fg="white",
                                       borderwidth=0, highlightthickness=0, relief="flat",
                                       bg="#02066F", width=120, height=120,
                                       command=self.search_window, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Place below home button with spacing
        self.search_button.place(x=5, y=205)  # Y-coordinate: 175 pixels below home button
        # Widget Registration: Add search button to theme system
        self.add_widget('bluebg', 'buttons', self.search_button)

        # Add Record Button: Create navigation button for creating new entries
        self.add_record_button = tk.Button(self.root, image=self.add_record_logo, text="New Log",
                                           compound="top", font=("Arial", 15), fg="white",
                                           borderwidth=0, highlightthickness=0, relief="flat",
                                           bg="#02066F", width=120, height=120,
                                           command=self.add_record_window, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Continue vertical spacing pattern
        self.add_record_button.place(x=5, y=385)  # Y-coordinate: 180 pixels below search
        # Theme Integration: Register add record button for styling
        self.add_widget('bluebg', 'buttons', self.add_record_button)

        # Logbook Button: Create navigation button for viewing all records
        self.logbook_button = tk.Button(self.root, image=self.logbook_logo, borderwidth=0,
                                        text="Logbook", compound="top", font=("Arial", 15),
                                        fg="white", highlightthickness=0, relief="flat",
                                        bg="#02066F", width=120, height=120,
                                        command=self.logbook, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Maintain consistent vertical spacing
        self.logbook_button.place(x=5, y=565)  # Y-coordinate: 180 pixels below add record
        # Widget Management: Add logbook button to theme system
        self.add_widget('bluebg', 'buttons', self.logbook_button)

        # Settings Button: Create navigation button for application preferences
        self.settings_button = tk.Button(self.root, image=self.settings_logo, borderwidth=0,
                                         text="Settings", compound="top", font=("Arial", 15),
                                         fg="white", highlightthickness=0, relief="flat",
                                         bg="#02066F", width=120, height=120,
                                         command=self.settings_page, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Continue spacing pattern down sidebar
        self.settings_button.place(x=5, y=745)  # Y-coordinate: 180 pixels below logbook
        # Theme Registration: Add settings button for colour management
        self.add_widget('bluebg', 'buttons', self.settings_button)

        # Logout Button: Create button for user session termination
        self.logout_button = tk.Button(self.root, image=self.logout_logo, borderwidth=0,
                                       text="Logout", compound="top", font=("Arial", 15),
                                       fg="white", highlightthickness=0, relief="flat",
                                       bg="#02066F", width=120, height=120,
                                       command=self.log_out, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Place at bottom of sidebar
        self.logout_button.place(x=5, y=920)  # Y-coordinate: 175 pixels below settings
        # Widget Registration: Add logout button to theme system
        self.add_widget('bluebg', 'buttons', self.logout_button)

        # Final Update: Process all sidebar widget creation
        self.root.update_idletasks()  # GUI update: Complete sidebar interface

    def file_to_dict(self):  # Method: Load user credentials from CSV file into dictionary
        """
        Method to convert user credentials CSV file into dictionary format.

        This method handles user data loading by:
        1. Processing GUI updates and clearing existing data
        2. Checking if user credentials file exists
        3. Reading CSV file row by row
        4. Extracting username and password from each row
        5. Building dictionary with usernames as keys and passwords as values

        The method uses file operations, data validation, and dictionary management
        to provide secure user credential storage and access.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Data Reset: Clear existing user credentials dictionary
        self.users_pw_dict.clear()  # Dictionary method: Remove all existing entries

        # File Existence Check: Verify user credentials file is available
        if os.path.exists("users&pw_file.csv"):  # Boolean: Check if credentials file exists
            # File Reading: Open credentials CSV file for processing
            with open("users&pw_file.csv", "r") as f:  # File object: User credentials file
                # CSV Reader: Create reader for structured data parsing
                reader = csv.reader(f)  # CSV reader: Handle comma-separated values

                # Row Processing: Read each user credential record
                for row in reader:  # List: Individual user record from CSV
                    # Data Validation: Ensure row has sufficient columns for username and password
                    if len(row) < 2:  # Integer comparison: Minimum column requirement
                        continue  # Control flow: Skip incomplete records

                    # Credential Extraction: Parse username and password from row
                    username = row[0]  # String: Username from first column
                    password = row[1]  # String: Password from second column

                    # Dictionary Storage: Add username-password pair to credentials dictionary
                    # Using username as key and password as value for lookup
                    self.users_pw_dict[username] = password  # Dictionary assignment: Key-value pair
        else:
            messagebox.showerror("Error", "Create a user account first.")

        # Final Update: Process credential loading completion
        self.root.update_idletasks()  # GUI update: Complete data loading operations

    def init_logos(self):
        """
        Method to load, resize, and prepare all image assets for the application.

        This method handles image preparation by:
        1. Loading all required image files from disk
        2. Resizing images to appropriate dimensions for interface
        3. Converting PIL images to tkinter-compatible format
        4. Storing image references for use throughout application

        The method uses image processing, file operations, and format conversion
        to prepare visual assets for consistent interface presentation.
        """
        # Interface Preparation: Process any pending GUI updates
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Navigation Image Loading: Load all sidebar button images
        home_image = Image.open("HomePage.png")  # PIL Image: Home button icon
        search_image = Image.open("SearchLogo.png")  # PIL Image: Search button icon
        add_record_image = Image.open("AddLogo.png")  # PIL Image: Add record button icon
        logbook_image = Image.open("LogbookLogo.png")  # PIL Image: Logbook button icon
        settings_image = Image.open("SettingsLogo.png")  # PIL Image: Settings button icon
        logout_image = Image.open("LogoutLogo.png")  # PIL Image: Logout button icon

        # Dashboard Image Loading: Load main page button images
        income_image = Image.open("income_logo.png")  # PIL Image: Income section icon
        expense_image = Image.open("expense_logo.png")  # PIL Image: Expense section icon

        # Navigation Image Resizing: Standardise all sidebar button icons to consistent size
        home_image = home_image.resize((100, 100))  # Tuple: Standard sidebar button dimensions
        search_image = search_image.resize((100, 100))  # Image resize: Consistent icon size
        add_record_image = add_record_image.resize((100, 100))  # Dimensions: 100x100 pixels
        logbook_image = logbook_image.resize((100, 100))  # Size standardisation: Square icons
        settings_image = settings_image.resize((100, 100))  # Consistent sizing: All navigation buttons
        logout_image = logout_image.resize((100, 100))  # Standard dimensions: 100 pixel square

        # Tkinter Conversion: Convert PIL images to tkinter-compatible PhotoImage format
        self.home_logo = ImageTk.PhotoImage(home_image)  # PhotoImage: Tkinter-ready home icon
        self.search_logo = ImageTk.PhotoImage(search_image)  # Image conversion: Search button
        self.add_record_logo = ImageTk.PhotoImage(add_record_image)  # Format conversion: Add record
        self.logbook_logo = ImageTk.PhotoImage(logbook_image)  # Tkinter format: Logbook button
        self.settings_logo = ImageTk.PhotoImage(settings_image)  # PhotoImage: Settings button
        self.logout_logo = ImageTk.PhotoImage(logout_image)  # Image format: Logout button

        # Dashboard Icon Conversion: Convert main page images to tkinter format
        self.income_logo = ImageTk.PhotoImage(income_image)  # PhotoImage: Income dashboard button
        self.expense_logo = ImageTk.PhotoImage(expense_image)  # Image conversion: Expense button

        # Application Logo Loading: Load and convert main application branding image
        self.original_receipt_img = Image.open("ReceiptrixLogo.png")  # PIL Image: Main app logo
        self.receipt_photo = ImageTk.PhotoImage(self.original_receipt_img)  # PhotoImage: App branding

        # Navigation Control Images: Load pagination button images
        previous_image = Image.open("Go_left.png")  # PIL Image: Previous page navigation
        next_image = Image.open("Next_Logo.png")  # PIL Image: Next page navigation

        # Navigation Button Resizing: Size pagination buttons for interface
        previous_image = previous_image.resize((110, 110))  # Tuple: Larger size for navigation clarity
        next_image = next_image.resize((110, 110))  # Dimensions: 110x110 pixels for visibility

        # Navigation Button Conversion: Convert to tkinter format
        self.previous_logo = ImageTk.PhotoImage(previous_image)  # PhotoImage: Previous page button
        self.next_logo = ImageTk.PhotoImage(next_image)  # Image conversion: Next page button

        # Action Button Images: Load edit and delete operation icons
        edit_image = Image.open("edit.png")  # PIL Image: Edit record action
        delete_image = Image.open("trash.png")  # PIL Image: Delete record action

        # Action Button Resizing: Size operation buttons for clear visibility
        edit_image = edit_image.resize((80, 80))  # Tuple: Medium size for action buttons
        delete_image = delete_image.resize((80, 80))  # Dimensions: 80x80 pixels for clarity

        # Action Button Conversion: Convert to tkinter-compatible format
        self.edit_logo = ImageTk.PhotoImage(edit_image)  # PhotoImage: Edit action button
        self.delete_logo = ImageTk.PhotoImage(delete_image)  # Image conversion: Delete button

        # Confirmation Button Images: Load save and cancel operation icons
        checked_image = Image.open("checked.png")  # PIL Image: Save/confirm action
        cross_image = Image.open("cross.png")  # PIL Image: Cancel/close action

        # Confirmation Button Resizing: Size control buttons consistently
        checked_image = checked_image.resize((80, 80))  # Tuple: Standard control button size
        cross_image = cross_image.resize((80, 80))  # Dimensions: 80x80 pixels for consistency

        # Confirmation Button Conversion: Convert to tkinter format
        self.checked_logo = ImageTk.PhotoImage(checked_image)  # PhotoImage: Confirm action button
        self.cross_logo = ImageTk.PhotoImage(cross_image)  # Image conversion: Cancel button

        # Final Processing: Complete image loading and preparation
        self.root.update_idletasks()  # GUI update: Finalise image asset preparation

    def search_window(self):  # Method: Create search type selection popup window
        """
        Method to create and display search type selection interface.

        This method handles search initiation by:
        1. Creating modal popup window for search type selection
        2. Applying appropriate theme styling to window
        3. Adding explanatory text and selection buttons
        4. Providing options for income or expense search
        5. Registering widgets with theme management system

        The method uses popup windows, user selection, and navigation
        to provide intuitive search functionality access.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Search Window Creation: Create modal popup for search type selection
        self.search_window_frame = tk.Toplevel(self.root)  # Toplevel widget: Independent search window
        self.search_window_frame.title("Search")  # String: Descriptive window title
        self.search_window_frame.geometry("650x150")  # String: Fixed window dimensions

        # Window Styling: Apply base styling and border
        self.search_window_frame.configure(bg="#02066F", highlightthickness=2,
                                           highlightbackground="white")
        # Window Behaviour: Make non-resizable and modal
        self.search_window_frame.resizable(False, False)  # Boolean tuple: Disable resizing
        self.search_window_frame.grab_set()  # Modal focus: Capture user attention

        # Theme Application: Apply conditional background based on user preference
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.search_window_frame.configure(bg="#000000")  # Hex colour: Dark mode background
        else:
            self.search_window_frame.configure(bg="#02066F")  # Hex colour: Light mode background

        # Instruction Label: Create text explaining search type selection
        self.expense_or_income_search = tk.Label(self.search_window_frame,
                                                 text="Are you searching for an expense or an income?",
                                                 font=("Arial", 20), bg="#02066F", fg="white")
        # Label Positioning: Centre horizontally near top of window
        self.expense_or_income_search.place(relx=0.5, y=30, anchor="center")
        # Widget Registration: Add instruction label to theme system
        self.add_widget('bluebg', 'labels', self.expense_or_income_search)

        # Income Search Button: Create button to select income search
        self.income_search_button = tk.Button(self.search_window_frame, text="Income",
                                              borderwidth=1, font=("Arial", 15),
                                              bg='black', fg='white',
                                              command=self.income_search_clear, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Place on right side of window
        self.income_search_button.place(relx=0.75, y=100, anchor="center")
        # Theme Management: Register income search button for styling
        self.add_widget('whitebg', 'buttons', self.income_search_button)

        # Expense Search Button: Create button to select expense search
        self.expense_search_button = tk.Button(self.search_window_frame, text="Expense",
                                               borderwidth=1, font=("Arial", 15),
                                               bg='black', fg='white',
                                               command=self.expense_search_clear, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Place on left side of window
        self.expense_search_button.place(relx=0.25, y=100, anchor="center")
        # Widget Registration: Add expense search button to theme system
        self.add_widget('whitebg', 'buttons', self.expense_search_button)

        # Visual Finalisation: Apply current theme to all search window elements
        self.apply_theme()  # Method call: Update all widget colours based on theme

    def income_search_clear(self):  # Method: Close search type window and open income search
        """
        Method to transition from search type selection to income search interface.

        This method handles the transition by:
        1. Destroying the search type selection window
        2. Calling the income search functionality

        The method uses window management and navigation
        to provide smooth user experience flow.
        """
        # Window Cleanup: Close search type selection popup
        self.search_window_frame.destroy()  # Widget destruction: Remove selection window

        # Navigation: Open income-specific search interface
        self.search_income()  # Method call: Show income search functionality

    def expense_search_clear(self):  # Method: Close search type window and open expense search
        """
        Method to transition from search type selection to expense search interface.

        This method handles the transition by:
        1. Destroying the search type selection window
        2. Calling the expense search functionality

        The method uses window management and navigation
        to provide smooth user experience flow.
        """
        # Window Cleanup: Close search type selection popup
        self.search_window_frame.destroy()  # Widget destruction: Remove selection window

        # Navigation: Open expense-specific search interface
        self.search_expense()  # Method call: Show expense search functionality

    def search_expense(self):  # Method: Create expense search interface with input field
        """
        Method to create and display expense search input interface.

        This method handles expense search setup by:
        1. Creating modal popup window for expense search
        2. Applying appropriate theme styling
        3. Adding search heading and input field
        4. Creating search button with keyboard shortcut
        5. Adding placeholder text to search field

        The method uses popup windows, input validation, and user interaction
        to provide comprehensive expense search capabilities.
        """
        # Search Window Creation: Create modal popup for expense search input
        self.search_window_searchbar_expense = tk.Toplevel(self.root)  # Toplevel widget: Expense search window
        self.search_window_searchbar_expense.title("Search")  # String: Window title
        self.search_window_searchbar_expense.geometry("650x150")  # String: Window dimensions

        # Window Styling: Apply background and border styling
        self.search_window_searchbar_expense.configure(bg="#02066F", highlightthickness=2,
                                                       highlightbackground="white")
        # Window Properties: Make non-resizable and modal
        self.search_window_searchbar_expense.resizable(False, False)  # Boolean tuple: Disable resizing
        self.search_window_searchbar_expense.grab_set()  # Modal behaviour: Focus capture

        # Theme Application: Apply conditional background based on user settings
        if self.dark_mode:  # Boolean: Dark theme preference check
            self.search_window_searchbar_expense.configure(bg="#000000")  # Dark background
        else:  # Light theme application
            self.search_window_searchbar_expense.configure(bg="#02066F")  # Light background

        # Search Heading: Create title label for expense search
        self.search_title_expense = tk.Label(self.search_window_searchbar_expense,
                                             text="Search Expenses", font=("Arial", 20),
                                             bg="#02066F", fg="white")
        # Heading Positioning: Centre horizontally at top of window
        self.search_title_expense.place(relx=0.5, y=30, anchor='center')
        # Widget Registration: Add heading to theme system
        self.add_widget('bluebg', 'labels', self.search_title_expense)

        # Search Input Field: Create entry widget for search terms
        self.search_bar_expense = tk.Entry(self.search_window_searchbar_expense,
                                           font=('Arial', 15), width=20,
                                           bg="white", fg="black")
        # Input Positioning: Centre horizontally below heading
        self.search_bar_expense.place(relx=0.5, y=65, anchor='center')
        # Theme Management: Register search input for styling
        self.add_widget('bluebg', 'entries', self.search_bar_expense)

        # Placeholder Text: Add helpful placeholder text to search field
        self.add_disappearing_text(self.search_bar_expense, "Search")  # Method call: Add placeholder

        # Search Button: Create button to execute expense search
        self.search_button_expense = tk.Button(self.search_window_searchbar_expense,
                                               text="Search", borderwidth=1,
                                               font=("Arial", 15), bg='black', fg='white',
                                               command=self.show_search_results_expense, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Centre horizontally at bottom of window
        self.search_button_expense.place(relx=0.5, y=110, anchor="center")
        # Widget Registration: Add search button to theme system
        self.add_widget('whitebg', 'buttons', self.search_button_expense)

        # Visual Application: Apply theme styling to all search elements
        self.apply_theme()  # Method call: Update widget colours

        # Keyboard Shortcuts: Set up Enter key for search execution
        self.search_window_searchbar_expense.unbind('<Return>')  # Event cleanup: Remove existing bindings
        # Event Binding: Make Enter key trigger search button
        self.search_window_searchbar_expense.bind('<Return>',
                                                  lambda event: self.search_button_expense.invoke())

    def search_income(self):  # Method: Create income search interface with input field
        """
        Method to create and display income search input interface.

        This method handles income search setup by:
        1. Creating modal popup window for income search
        2. Applying appropriate theme styling based on user preference
        3. Adding search heading and input field with placeholder text
        4. Creating search button with keyboard shortcut support
        5. Registering all widgets with theme management system

        The method uses popup windows, input validation, and user interaction
        to provide comprehensive income search capabilities.
        """
        # Search Window Creation: Create modal popup for income search input
        self.search_window_searchbar_income = tk.Toplevel(self.root)  # Toplevel widget: Income search window
        self.search_window_searchbar_income.title("Search")  # String: Window title
        self.search_window_searchbar_income.geometry("650x150")  # String: Window dimensions

        # Window Styling: Apply background colour and border styling
        self.search_window_searchbar_income.configure(bg="#02066F", highlightthickness=2,
                                                      highlightbackground="white")
        # Window Properties: Make non-resizable and modal
        self.search_window_searchbar_income.resizable(False, False)  # Boolean tuple: Disable resizing
        self.search_window_searchbar_income.grab_set()  # Modal behaviour: Focus capture for search

        # Theme Application: Apply conditional background based on user settings
        if self.dark_mode:  # Boolean: Dark theme preference check
            self.search_window_searchbar_income.configure(bg="#000000")  # Hex colour: Dark background
        else:  # Light theme application
            self.search_window_searchbar_income.configure(bg="#02066F")  # Hex colour: Light background

        # Search Heading: Create title label for income search interface
        self.search_title_income = tk.Label(self.search_window_searchbar_income,
                                            text="Search Incomes", font=("Arial", 20),
                                            bg="#02066F", fg="white")
        # Heading Positioning: Centre horizontally at top of search window
        self.search_title_income.place(relx=0.5, y=30, anchor='center')
        # Widget Registration: Add heading to theme management system
        self.add_widget('bluebg', 'labels', self.search_title_income)

        # Search Input Field: Create entry widget for income search terms
        self.search_bar_income = tk.Entry(self.search_window_searchbar_income,
                                          font=('Arial', 15), width=20,
                                          bg="white", fg="black")
        # Input Positioning: Centre horizontally below heading
        self.search_bar_income.place(relx=0.5, y=65, anchor='center')
        # Theme Management: Register search input field for colour updates
        self.add_widget('bluebg', 'entries', self.search_bar_income)

        # Placeholder Text: Add helpful placeholder text to guide user input
        self.add_disappearing_text(self.search_bar_income, "Search")  # Method call: Add interactive placeholder

        # Search Button: Create button to execute income search functionality
        self.search_button_income = tk.Button(self.search_window_searchbar_income,
                                              text="Search", borderwidth=1,
                                              font=("Arial", 15), bg='black', fg='white',
                                              command=self.show_search_results_income, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Centre horizontally at bottom of search window
        self.search_button_income.place(relx=0.5, y=110, anchor="center")
        # Widget Registration: Add search button to theme system
        self.add_widget('whitebg', 'buttons', self.search_button_income)

        # Visual Application: Apply current theme styling to all search elements
        self.apply_theme()  # Method call: Update widget colours based on theme

        # Keyboard Shortcuts: Set up Enter key for convenient search execution
        self.search_window_searchbar_income.unbind('<Return>')  # Event cleanup: Remove existing Enter bindings
        # Event Binding: Make Enter key trigger search button for user convenience
        self.search_window_searchbar_income.bind('<Return>',
                                                 lambda event: self.search_button_income.invoke())

    def show_search_results_expense(self):  # Method: Display expense search results in scrollable window
        """
        Method to create and display expense search results interface.

        This method handles expense search results by:
        1. Getting search keyword from input field
        2. Closing search input window and creating results window
        3. Setting up scrollable text area for results display
        4. Applying appropriate theme styling to results interface
        5. Calling method to populate results with matching expenses

        The method uses window management, text display, and scrolling
        to provide comprehensive search results presentation.
        """
        # Search Term Collection: Get user's search keyword from input field
        self.search_keyword_expense = self.search_bar_expense.get()  # String: User's search term

        # Window Transition: Close search input window
        self.search_window_searchbar_expense.destroy()  # Widget destruction: Remove search input window

        # Results Window Creation: Create new popup for displaying search results
        self.search_results_expense = tk.Toplevel(self.root)  # Toplevel widget: Results display window
        self.search_results_expense.title("Search Results")  # String: Descriptive window title
        self.search_results_expense.geometry("800x500")  # String: Larger window for results display

        # Window Styling: Apply background colour and border styling
        self.search_results_expense.configure(bg="#02066F", highlightthickness=2,
                                              highlightbackground="white")
        # Window Properties: Make non-resizable and modal
        self.search_results_expense.resizable(False, False)  # Boolean tuple: Disable window resizing
        self.search_results_expense.grab_set()  # Modal focus: Capture user attention

        # Theme Application: Apply conditional background based on user preference
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.search_results_expense.configure(bg="#000000")  # Hex colour: Dark mode background
        else:  # Light theme handling
            self.search_results_expense.configure(bg="#02066F")  # Hex colour: Light mode background

        # Results Heading: Create title label for search results display
        self.search_results_title_expense = tk.Label(self.search_results_expense,
                                                     text="Search Results", font=("Arial", 20),
                                                     bg="#02066F", fg="white")
        # Heading Positioning: Centre horizontally at top of results window
        self.search_results_title_expense.place(relx=0.5, y=30, anchor='center')
        # Widget Registration: Add results heading to theme system
        self.add_widget('bluebg', 'labels', self.search_results_title_expense)

        # Results Text Area: Create scrollable text widget for displaying search results
        self.search_results_frame_expense = tk.Text(self.search_results_expense,
                                                    font=('Arial', 15), wrap=tk.WORD)

        # Text Area Theme: Apply conditional styling based on user preference
        if self.dark_mode:  # Boolean: Dark theme check for text area
            self.search_results_frame_expense.configure(bg="#000000", fg="white")  # Dark text styling
        else:  # Light theme styling for text area
            self.search_results_frame_expense.configure(bg="#FFFFFF", fg="black")  # Light text styling

        # Text Area Layout: Pack text widget to fill available space with padding
        self.search_results_frame_expense.pack(fill=tk.BOTH, expand=True, padx=10, pady=(60, 10))

        # Scrollbar Creation: Create vertical scrollbar for text area navigation
        scrollbar = tk.Scrollbar(self.search_results_frame_expense)  # Scrollbar widget: Vertical navigation
        # Scrollbar Positioning: Pack scrollbar to right side filling vertical space
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Scrollbar Integration: Connect text area scrolling to scrollbar
        self.search_results_frame_expense.config(yscrollcommand=scrollbar.set)  # Text to scrollbar connection
        scrollbar.config(command=self.search_results_frame_expense.yview)  # Scrollbar to text connection

        # Results Population: Get and display matching expense records
        self.getsearch_results_expense()  # Method call: Load and display search results

    def show_search_results_income(self):  # Method: Display income search results in scrollable interface
        """
        Method to create and display income search results interface.

        This method handles income search results by:
        1. Retrieving search keyword from input field
        2. Closing search input window and creating results display
        3. Setting up scrollable text area with theme-appropriate styling
        4. Creating integrated scrollbar for navigation
        5. Calling method to populate results with matching income records

        The method uses window management, text display, and user interface design
        to provide comprehensive search results presentation.
        """
        # Search Term Retrieval: Get user's search keyword from income input field
        self.search_keyword_income = self.search_bar_income.get()  # String: User's income search term

        # Window Management: Close search input window to show results
        self.search_window_searchbar_income.destroy()  # Widget destruction: Remove search input interface

        # Results Window Setup: Create new popup window for displaying search results
        self.search_results_income = tk.Toplevel(self.root)  # Toplevel widget: Income results window
        self.search_results_income.title("Search Results")  # String: Window title for results
        self.search_results_income.geometry("800x500")  # String: Larger dimensions for result display

        # Window Configuration: Apply background styling and border properties
        self.search_results_income.configure(bg="#02066F", highlightthickness=2,
                                             highlightbackground="white")
        # Window Behaviour: Make non-resizable and modal for focus
        self.search_results_income.resizable(False, False)  # Boolean tuple: Disable window resizing
        self.search_results_income.grab_set()  # Modal behaviour: Capture user focus

        # Theme Configuration: Apply conditional background based on user settings
        if self.dark_mode:  # Boolean: Dark theme preference check
            self.search_results_income.configure(bg="#000000")  # Hex colour: Dark background for results
        else:  # Light theme application
            self.search_results_income.configure(bg="#02066F")  # Hex colour: Light background for results

        # Results Title: Create heading label for income search results
        self.search_results_title_income = tk.Label(self.search_results_income,
                                                    text="Search Results", font=("Arial", 20),
                                                    bg="#02066F", fg="white")
        # Title Positioning: Centre horizontally at top of results window
        self.search_results_title_income.place(relx=0.5, y=30, anchor='center')
        # Widget Registration: Add results title to theme management system
        self.add_widget('bluebg', 'labels', self.search_results_title_income)

        # Results Display Area: Create scrollable text widget for income search results
        self.search_results_frame_income = tk.Text(self.search_results_income,
                                                   font=('Arial', 15), wrap=tk.WORD)

        # Text Widget Theme: Apply conditional styling based on theme preference
        if self.dark_mode:  # Boolean: Check for dark theme setting
            self.search_results_frame_income.configure(bg="#000000", fg="white")  # Dark theme text colours
        else:  # Light theme styling application
            self.search_results_frame_income.configure(bg="#FFFFFF", fg="black")  # Light theme text colours

        # Text Widget Layout: Pack text area to fill window space with appropriate padding
        self.search_results_frame_income.pack(fill=tk.BOTH, expand=True, padx=10, pady=(60, 10))

        # Scrollbar Setup: Create vertical scrollbar for text area navigation
        scrollbar = tk.Scrollbar(self.search_results_frame_income)  # Scrollbar widget: Navigation control
        # Scrollbar Layout: Position scrollbar on right side filling vertical space
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Scrollbar Connection: Link text area scrolling with scrollbar movement
        self.search_results_frame_income.config(yscrollcommand=scrollbar.set)  # Text widget to scrollbar
        scrollbar.config(command=self.search_results_frame_income.yview)  # Scrollbar to text widget

        # Results Loading: Get and display matching income records
        self.getsearch_results_income()  # Method call: Load and display income search results

    def getsearch_results_expense(self):  # Method: Search and display matching expense records
        """
        Method to search expense data and display matching results.

        This method handles expense search processing by:
        1. Validating search term is not empty
        2. Clearing previous results from display area
        3. Reading user's expense CSV file if it exists
        4. Searching through each record for matching terms
        5. Displaying found results or appropriate messages

        The method uses file operations, string matching, and text display
        to provide comprehensive expense search functionality.
        """
        # Search Term Processing: Get and clean user's search keyword
        search_term = self.search_keyword_expense.strip()  # String: Cleaned search term without whitespace

        # Input Validation: Check if user entered a search term
        if not search_term:  # Boolean: Check for empty search term
            # Clear Display: Remove any previous results from text area
            self.search_results_frame_expense.delete(1.0, tk.END)  # Text deletion: Clear all content
            # User Message: Display instruction for empty search
            self.search_results_frame_expense.insert(tk.END, "Please enter a search term.")
            return  # Early return: Exit method without searching

        # Display Preparation: Clear previous search results from text area
        self.search_results_frame_expense.delete(1.0, tk.END)  # Text clearing: Remove old results

        # File Path Setup: Create user-specific expense filename
        filename = self.username + "_expense.csv"  # String: User's expense data file

        # File Existence Check: Verify user has expense data to search
        if os.path.exists(filename):  # Boolean: Check if expense file exists
            try:  # Error handling: Attempt to read and search expense file
                # File Reading: Open expense CSV file for searching
                with open(filename, 'r') as file:  # File object: User's expense data
                    # Header Skip: Skip first line containing column names
                    next(file)  # Iterator: Skip CSV header row
                    # Data Reading: Read all remaining lines from file
                    lines = file.readlines()  # List: All expense records as strings
                    found_count = 0  # Integer: Counter for matching records

                    # Record Processing: Search through each expense record
                    for i, line in enumerate(lines, 1):  # Enumeration: Line number and content
                        # Case-Insensitive Search: Check if search term appears in record
                        if search_term.lower() in line.lower():  # Boolean: String containment check
                            # Result Display: Add matching record to results area
                            self.search_results_frame_expense.insert(tk.END, f"Expense #{i}: {line}")
                            found_count += 1  # Arithmetic: Increment match counter

                    # No Results Handling: Display message if no matches found
                    if found_count == 0:  # Integer comparison: Check for no matches
                        # No Matches Message: Inform user no records matched search
                        self.search_results_frame_expense.insert(tk.END,
                                                                 "No expenses found that matched the search term.")

            # Error Handling: Catch file reading problems
            except Exception as e:
                # Debug Output: Print error message for troubleshooting
                print(f"Error reading expense file: {e}")  # String formatting: Error information

        else:  # No File Handling: Handle case where expense file doesn't exist
            # No Data Message: Inform user no expense data is available
            self.search_results_frame_expense.insert(tk.END, "No expenses found.")

    def getsearch_results_income(self):  # Method: Search and display matching income records
        """
        Method to search income data and display matching results.

        This method handles income search processing by:
        1. Validating and cleaning user's search term
        2. Clearing previous results from display interface
        3. Reading user's income CSV file if available
        4. Performing case-insensitive search through records
        5. Displaying matching results with appropriate messaging

        The method uses file operations, string processing, and user interface updates
        to provide comprehensive income search capabilities.
        """
        # Search Term Preparation: Get and clean user's search input
        search_term = self.search_keyword_income.strip()  # String: Trimmed search term

        # Input Validation: Ensure user provided a search term
        if not search_term:  # Boolean: Check for empty or whitespace-only input
            # Results Clearing: Remove any previous search results
            self.search_results_frame_income.delete(1.0, tk.END)  # Text deletion: Clear display area
            # User Guidance: Display message prompting for search input
            self.search_results_frame_income.insert(tk.END, "Please enter a search term.")
            return  # Method termination: Exit without performing search

        # Display Reset: Clear previous search results from interface
        self.search_results_frame_income.delete(1.0, tk.END)  # Text clearing: Remove old content

        # Filename Construction: Build user-specific income data filename
        filename = self.username + "_income.csv"  # String: User's income data file path

        # File Availability Check: Verify income data file exists for searching
        if os.path.exists(filename):  # Boolean: Check file existence
            try:  # Exception handling: Attempt file reading and searching
                # File Access: Open income CSV file for data processing
                with open(filename, 'r') as file:  # File object: Income data file
                    # Header Skipping: Skip CSV header row
                    next(file)  # Iterator advancement: Skip column names
                    # Content Reading: Load all income records
                    lines = file.readlines()  # List: All income records as text lines
                    found_count = 0  # Integer: Initialise match counter

                    # Record Iteration: Process each income record for matches
                    for i, line in enumerate(lines, 1):  # Enumeration: Record number and content
                        # Pattern Matching: Perform case-insensitive search
                        if search_term.lower() in line.lower():  # Boolean: Check term presence
                            # Result Addition: Add matching record to display
                            self.search_results_frame_income.insert(tk.END, f"Income #{i}: {line}")
                            found_count += 1  # Counter increment: Track found matches

                    # Empty Results Handling: Display message when no matches found
                    if found_count == 0:  # Integer comparison: Check for zero matches
                        # No Results Message: Inform user of unsuccessful search
                        self.search_results_frame_income.insert(tk.END,
                                                                "No incomes found that matched the search term.")

            # Exception Management: Handle file reading errors
            except Exception as e:
                # Error Reporting: Output error information for debugging
                print(f"Error reading income file: {e}")  # Formatted string: Error details

        else:  # File Not Found: Handle missing income data file
            # No Data Message: Inform user that no income data exists
            self.search_results_frame_income.insert(tk.END, "No incomes found.")

    def add_record_window(self):  # Method: Create record type selection popup for adding new entries
        """
        Method to create and display record type selection interface for adding new entries.

        This method handles new record creation by:
        1. Processing GUI updates and creating modal popup window
        2. Applying appropriate theme styling to window
        3. Adding explanatory text and selection buttons
        4. Providing options for expense or income record creation
        5. Registering widgets with theme management system

        The method uses popup windows, user selection, and navigation
        to provide intuitive new record creation functionality.
        """
        # Interface Preparation: Process any pending GUI updates
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Selection Window Creation: Create modal popup for record type selection
        self.expense_or_income = tk.Toplevel(self.root)  # Toplevel widget: Record type selection window
        self.expense_or_income.title("Add Record")  # String: Descriptive window title
        self.expense_or_income.geometry("650x150")  # String: Fixed window dimensions

        # Window Styling: Apply background colour and border properties
        self.expense_or_income.configure(bg="#02066F", highlightthickness=2,
                                         highlightbackground="white")
        # Window Behaviour: Make non-resizable and modal
        self.expense_or_income.resizable(False, False)  # Boolean tuple: Disable window resizing
        self.expense_or_income.grab_set()  # Modal focus: Capture user attention

        # Theme Application: Apply conditional background based on user preference
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.expense_or_income.configure(bg="#000000")  # Hex colour: Dark mode background
        else:  # Light theme handling
            self.expense_or_income.configure(bg="#02066F")  # Hex colour: Light mode background

        # Question Label: Create instructional text for record type selection
        self.question_in_popup = tk.Label(self.expense_or_income,
                                          text="Are you adding an expense or an income?",
                                          font=("Arial", 20), bg="#02066F", fg="white")
        # Label Positioning: Centre horizontally at top of selection window
        self.question_in_popup.place(relx=0.5, y=30, anchor="center")
        # Widget Registration: Add question label to theme management system
        self.add_widget('bluebg', 'labels', self.question_in_popup)

        # Expense Button: Create button to select expense record creation
        self.expense_button = tk.Button(self.expense_or_income, text="Expense",
                                        font=("Arial", 15), fg="white", bg="#000000",
                                        command=self.expense_clear, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Place on left side of selection window
        self.expense_button.place(relx=0.25, y=100, anchor="center")
        # Theme Management: Register expense button for styling updates
        self.add_widget('whitebg', 'buttons', self.expense_button)

        # Income Button: Create button to select income record creation
        self.income_button = tk.Button(self.expense_or_income, text="Income",
                                       font=("Arial", 15), fg="white", bg="#000000",
                                       command=self.income_clear, cursor="hand2") #v1.9 changes added in cursor change
        # Button Positioning: Place on right side of selection window
        self.income_button.place(relx=0.75, y=100, anchor="center")
        # Widget Registration: Add income button to theme system
        self.add_widget('whitebg', 'buttons', self.income_button)

        # Visual Finalisation: Apply current theme to all selection window elements
        self.apply_theme()  # Method call: Update widget colours based on theme

    def income_clear(self):  # Method: Close selection window and open income creation interface
        """
        Method to transition from record type selection to income creation interface.

        This method handles the transition by:
        1. Destroying the record type selection window
        2. Calling the income creation functionality

        The method uses window management and navigation
        to provide smooth user experience flow.
        """
        # Window Cleanup: Close record type selection popup
        self.expense_or_income.destroy()  # Widget destruction: Remove selection window

        # Navigation: Open income-specific creation interface
        self.add_income()  # Method call: Show income creation functionality

    def expense_clear(self):  # Method: Close selection window and open expense creation interface
        """
        Method to transition from record type selection to expense creation interface.

        This method handles the transition by:
        1. Destroying the record type selection window
        2. Calling the expense creation functionality

        The method uses window management and navigation
        to provide smooth user experience flow.
        """
        # Window Cleanup: Close record type selection popup
        self.expense_or_income.destroy()  # Widget destruction: Remove selection window

        # Navigation: Open expense-specific creation interface
        self.add_expense()  # Method call: Show expense creation functionality

    def add_income(self):  # Method: Create and display income entry form interface
        """
        Method to create and display the income entry form interface.

        This method handles income entry form creation by:
        1. Processing GUI updates and creating modal popup window
        2. Applying appropriate theme styling based on user preference
        3. Creating input fields for all income record components
        4. Adding placeholder text and validation indicators
        5. Setting up submit and cancel buttons with keyboard shortcuts
        6. Registering all widgets with theme management system

        The method uses popup windows, form creation, and user interaction
        to provide comprehensive income entry capabilities.
        """
        # Interface Preparation: Process any pending GUI updates
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Income Form Window: Create modal popup for income data entry
        self.income_window = tk.Toplevel(self.root)  # Toplevel widget: Income entry window
        self.income_window.title("Add Income")  # String: Descriptive window title
        self.income_window.geometry("900x550")  # String: Window dimensions for form layout #v2.0 changes Increased window width to accomodate longer descriptions

        # Window Styling: Apply background colour and border properties
        self.income_window.configure(bg="#02066F", highlightthickness=2,
                                     highlightbackground="white")
        # Window Behaviour: Make non-resizable and modal
        self.income_window.resizable(False, False)  # Boolean tuple: Disable window resizing
        self.income_window.grab_set()  # Modal focus: Capture user attention for form completion

        # Theme Application: Apply conditional background based on user settings
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.income_window.configure(bg="#000000")  # Hex colour: Dark mode background
        else:  # Light theme handling
            self.income_window.configure(bg="#02066F")  # Hex colour: Light mode background

        # Form Title: Create large heading for income entry form
        self.income_title = tk.Label(self.income_window, text="Record a new income",
                                     font=("Arial", 30, "bold"), bg="#02066F", fg='white')
        # Title Positioning: Centre horizontally at top of form
        self.income_title.place(relx=0.5, y=50, anchor='center')
        # Widget Registration: Add title to theme management system
        self.add_widget('bluebg', 'labels', self.income_title)

        # Date Label: Create label for date of payment input field
        self.add_DOP = tk.Label(self.income_window, text="Date of Payment*:",
                                font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Right-aligned for form consistency
        self.add_DOP.place(relx=0.2, y=100, anchor='e') #v2.0 changes sorted according to new size of window
        # Theme Management: Register date label for colour updates
        self.add_widget('bluebg', 'labels', self.add_DOP)

        # Date Entry: Create input field for date of payment
        self.DOP_income = tk.Entry(self.income_window, font=('Arial', 15),
                                   width=63, bg="white", fg="black") # v2.0 changes Increased width to adjust to the size of window
        # Entry Positioning: Left-aligned adjacent to label
        self.DOP_income.place(relx=0.21, y=100, anchor='w')  # v2.0 changes sorted according to new size of window
        # Placeholder Text: Add helpful date format guidance
        self.add_disappearing_text(self.DOP_income, "DD/MM/YYYY")  # Method call: Add format hint
        # Widget Registration: Add date entry to theme system
        self.add_widget('bluebg', 'entries', self.DOP_income)

        # Personnel Label: Create label for income source input field
        self.add_income_personnel = tk.Label(self.income_window, text="Income Personnel*:",
                                             font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Maintain consistent right alignment
        self.add_income_personnel.place(relx=0.2, y=150, anchor='e') #v2.0 changes sorted according to new size of window
        # Theme Management: Register personnel label for styling
        self.add_widget('bluebg', 'labels', self.add_income_personnel)

        # Personnel Entry: Create input field for income source information
        self.income_personnel_entry = tk.Entry(self.income_window, font=('Arial', 15),
                                               width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to the size of window
        # Entry Positioning: Left-aligned with consistent spacing
        self.income_personnel_entry.place(relx=0.21, y=150, anchor='w') #v2.0 changes sorted according to new size of window
        # Placeholder Text: Add helpful guidance for income source
        self.add_disappearing_text(self.income_personnel_entry, "Where did it come from?")
        # Widget Registration: Add personnel entry to theme system
        self.add_widget('bluebg', 'entries', self.income_personnel_entry)

        # Amount Label: Create label for income amount input field
        self.add_amount = tk.Label(self.income_window, text="Amount*:",
                                   font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Continue consistent right alignment pattern
        self.add_amount.place(relx=0.2, y=200, anchor='e') #v2.0 changes sorted according to new size of window
        # Theme Management: Register amount label for colour updates
        self.add_widget('bluebg', 'labels', self.add_amount)

        # Amount Entry: Create input field for income amount value
        self.amount_entry = tk.Entry(self.income_window, font=('Arial', 15),
                                     width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to the size of window
        # Entry Positioning: Left-aligned with form spacing consistency
        self.amount_entry.place(relx=0.21, y=200, anchor='w') #v2.0 changes sorted according to new size of window
        # Placeholder Text: Add amount input guidance
        self.add_disappearing_text(self.amount_entry, "Amount")  # Method call: Add placeholder
        # Widget Registration: Add amount entry to theme system
        self.add_widget('bluebg', 'entries', self.amount_entry)

        # Description Label: Create label for optional description field
        self.add_desc_income = tk.Label(self.income_window, text="Description:",
                                        font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Maintain form alignment consistency
        self.add_desc_income.place(relx=0.2, y=250, anchor='e') #v2.0 changes sorted according to new size of window
        # Theme Management: Register description label for styling
        self.add_widget('bluebg', 'labels', self.add_desc_income)

        # Description Entry: Create input field for optional income description
        self.desc_entry_income = tk.Entry(self.income_window, font=('Arial', 15),
                                          width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to the size of window
        # Entry Positioning: Left-aligned with consistent form spacing
        self.desc_entry_income.place(relx=0.21, y=250, anchor='w') #v2.0 changes sorted according to new size of window
        # Placeholder Text: Add description guidance
        self.add_disappearing_text(self.desc_entry_income, "Description")
        # Widget Registration: Add description entry to theme system
        self.add_widget('bluebg', 'entries', self.desc_entry_income)

        # Required Fields Notice: Create informational label about required fields
        self.indicate_required_fields = tk.Label(self.income_window,
                                                 text="* indicates required fields",
                                                 font=("Arial", 10), bg="#02066F", fg="white")
        # Notice Positioning: Centre below form fields for visibility
        self.indicate_required_fields.place(relx=0.5, y=300, anchor='center')
        # Widget Registration: Add notice to theme management system
        self.add_widget('bluebg', 'labels', self.indicate_required_fields)

        # Cancel Button: Create button to close form without saving
        self.cancel_income = tk.Button(self.income_window, text="Cancel",
                                       font=("Arial", 20), fg="white", bg="#000000",
                                       command=self.income_window.destroy,
                                       width=10, height=2, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Left side of button area
        self.cancel_income.place(relx=0.3, y=375, anchor='center')

        # Submit Button: Create button to validate and save income entry
        self.submit_income = tk.Button(self.income_window, text="Submit",
                                       font=("Arial", 20), fg="white", bg="#000000",
                                       command=self.log_income,
                                       width=10, height=2, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Right side of button area
        self.submit_income.place(relx=0.7, y=375, anchor='center')

        # Keyboard Shortcuts: Set up Enter key for form submission
        self.income_window.unbind('<Return>')  # Event cleanup: Remove existing Enter bindings
        # Event Binding: Make Enter key trigger submit button
        self.income_window.bind('<Return>', lambda event: self.submit_income.invoke())

        # Visual Finalisation: Apply current theme to all form elements
        self.apply_theme()  # Method call: Update widget colours based on theme

    def log_income(self):  # Method: Validate and process income entry data
        """
        Method to validate income form data and save to file.

        This method handles income logging by:
        1. Processing GUI updates and collecting form data
        2. Validating date format and range constraints
        3. Validating amount format and numerical limits
        4. Checking required fields are completed
        5. Saving valid data and providing user feedback
        6. Refreshing interface and closing form window

        The method uses data validation, file operations, and user feedback
        to provide secure income data processing.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Form Data Collection: Get values from all input fields
        Amount = self.amount_entry.get()  # String: Amount value from entry field
        DOP = self.DOP_income.get()  # String: Date of payment from entry field
        Personnel = self.income_personnel_entry.get()  # String: Income source from entry field
        Description = self.desc_entry_income.get()  # String: Optional description from entry field

        # Date Validation: Validate date format and range constraints
        try:  # Exception handling: Attempt date validation
            # Date Format Parsing: Convert string to datetime for validation
            entered_date = datetime.strptime(DOP, "%d/%m/%Y")  # Datetime: Parsed date object

            # Future Date Check: Prevent future date entries
            if entered_date > datetime.today():  # Boolean: Future date validation
                raise ValueError("Date in future")  # Exception: Invalid future date
            # Historical Range Check: Ensure reasonable date boundaries
            elif entered_date.year < 1950:  # Integer: Year boundary validation
                raise ValueError("Year too early")  # Exception: Date too historical

        # Date Error Handling: Manage date parsing and validation exceptions
        except Exception:
            # User Error Message: Comprehensive date validation requirements
            messagebox.showerror(title="Error",
                                 message="Date must be in DD/MM/YYYY format, not in the future and after 1950",
                                 parent=self.income_window)
            return  # Early return: Exit method without saving

        # v1.4 Changes

        try:  # Exception handling: Attempt personnel name validation
            if len(Personnel) > 30:  # Boolean: Personnel name too long
                raise ValueError("Personnel too long")  # Exception: Personnel name too long

        except ValueError:
            # User Error Message: Comprehensive date validation requirements
            messagebox.showerror(title="Error",
                                 message="Personnel name too long", parent=self.income_window)
            return  # Early return: Exit method without saving

        # Amount Validation: Validate numerical format and range constraints
        try:  # Exception handling: Attempt amount validation
            if '+' in Amount:  # Check fo symbols #v1.7
                raise ValueError("Symbols")  # Exception: No symbolsamount - #v1.7
            # Numeric Conversion: Parse string to float for numerical validation
            amount_value = float(Amount)  # Float: Numeric representation of expense amount

            if amount_value < 0:  # Numeric comparison: Negative amount validation - #v1.7
                raise ValueError("Negative amount")  # Exception: Invalid negative amount - #v1.7
            if amount_value == 0:  # Numeric comparison: Zero amount validation #v1.7
                raise ValueError("Zero amount")  # Exception: Invalid zero amount - #v1.7
            # Maximum Value Check: Enforce upper limit constraint
            if amount_value >= 10000000:  # Numeric comparison: Limit validation
                raise ValueError("Amount too large")  # Exception: Exceeds maximum limit

            # Decimal Precision Validation: Check decimal place formatting
            parts = Amount.split('.')  # List: Amount components split by decimal point
            # Precision Check: Ensure maximum two decimal places
            if len(parts) == 2 and len(parts[1]) > 2:  # Boolean: Decimal places validation
                raise ValueError("Too many decimal places")  # Exception: Excessive precision
            # Format Integrity: Ensure single decimal point
            if len(parts) > 2:  # Integer: Multiple decimal points check
                raise ValueError("Invalid number format")  # Exception: Format error

        # Amount Error Handling: Manage numeric validation exceptions
        except ValueError:
            # Detailed Error Message: Comprehensive amount requirements
            messagebox.showerror(title="Error",
                                 message="Amount must be a valid number less than 10,000,000 and up to 2 decimal places",
                                 parent=self.income_window)
            return  # Early return: Prevent saving with invalid amount

        # v2.0 changes: Add in description character limitations
        try:
            if len(Description) > 50:  # Boolean: Personnel name too long
                raise ValueError("Description too long")  # Exception: Personnel name too long

        except ValueError:
            # User Error Message: Comprehensive date validation requirements
            messagebox.showerror(title="Error",
                                 message="Description too long", parent=self.income_window)
            return  # Early return: Exit method without saving

        # Required Fields Check: Ensure all mandatory fields are completed
        # Placeholder Check: Verify fields don't contain placeholder text
        if Amount == "Amount" or DOP == "DD/MM/YYYY" or Personnel == "Where did it come from?":
            # Required Fields Error: Show message for incomplete form
            messagebox.showerror(title="Error", message="Please fill in all required fields", parent=self.income_window)
            return  # Early return: Exit without saving incomplete data
        else:  # Validation Success: All checks passed
            # Data Persistence: Save validated income data to file
            self.save_income()  # Method call: Write income data to CSV

            # Success Feedback: Notify user of successful income logging
            messagebox.showinfo(title="Success", message="Income successfully logged", parent=self.income_window)

            # Interface Update: Refresh current page to show new data
            self.refresh_page()  # Method call: Reload current page content

            # Window Cleanup: Close income entry form
            self.income_window.destroy()  # Widget destruction: Remove form window

    def save_income(self):  # Method: Save income data to user's CSV file
        """
        Method to save income data to user-specific CSV file.

        This method handles income data persistence by:
        1. Getting username and creating filename
        2. Collecting all form data from entry fields
        3. Checking if file exists or needs creation
        4. Appending data to existing file or creating new file
        5. Clearing form fields after successful save

        The method uses file operations, data formatting, and form management
        to provide reliable income data storage.
        """
        # User Identification: Get current username for file naming
        username = self.username  # String: Current user's identifier
        # Filename Creation: Build user-specific income filename
        filename = username + "_income.csv"  # String: User's income data file

        # Form Data Collection: Get all values from entry fields
        DOP = self.DOP_income.get()  # String: Date of payment from form
        income_personnel = self.income_personnel_entry.get()  # String: Income source
        amount = self.amount_entry.get()  # String: Income amount value
        desc = self.desc_entry_income.get()  # String: Income description

        # Interface Update: Process GUI changes during save operation
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # File Existence Check: Determine if file needs creation or appending
        if not os.path.exists(filename):  # Boolean: Check if income file exists
            # File Creation: Create new income file with header and first record
            self.create_file_income(filename, DOP, income_personnel, amount, desc)
        else:  # File Exists: Append new record to existing file
            # File Appending: Open existing file in append mode
            with open(filename, "a", newline="") as f:  # File object: Income data file
                # CSV Writer: Create writer for structured data formatting
                writer = csv.writer(f)  # CSV writer: Handle comma-separated values

                # Description Handling: Check if description field is placeholder or actual data
                if desc == "Description":  # String comparison: Check for placeholder text
                    # Empty Description: Write record with "empty" description marker
                    writer.writerow([DOP, income_personnel, amount, "empty"])
                else:  # Actual Description: Write record with user-provided description
                    # Complete Data: Write record with all user data
                    writer.writerow([DOP, income_personnel, amount, desc])

        # Form Cleanup: Clear all entry fields after successful save
        self.DOP_income.delete(0, 'end')  # Entry clearing: Remove date input
        self.income_personnel_entry.delete(0, 'end')  # Entry clearing: Remove personnel input
        self.amount_entry.delete(0, 'end')  # Entry clearing: Remove amount input
        self.desc_entry_income.delete(0, 'end')  # Entry clearing: Remove description input

        # Final Update: Process form cleanup completion
        self.root.update_idletasks()  # GUI update: Complete form clearing

    def create_file_income(self, filename, DOP, income_personnel, amount, desc):  # Method: Create new income CSV file
        """
        Method to create new income CSV file with header and first record.

        This method handles new file creation by:
        1. Processing GUI updates for smooth operation
        2. Creating new CSV file in write mode
        3. Writing header row with column names
        4. Writing first income record with proper description handling
        5. Clearing form fields after file creation

        Parameters:
        - filename (str): Name of CSV file to create
        - DOP (str): Date of payment for first record
        - income_personnel (str): Income source for first record
        - amount (str): Income amount for first record
        - desc (str): Description for first record

        The method uses file creation, CSV formatting, and form management
        to establish new income data storage.
        """
        # Interface Update: Process GUI changes during file creation
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # File Creation: Create new income CSV file with structured format
        with open(filename, "w", newline="") as f:  # File object: New income data file
            # CSV Writer: Create writer for structured data formatting
            writer = csv.writer(f)  # CSV writer: Handle comma-separated value formatting

            # Header Row: Write column names as first row of file
            writer.writerow(["DOP", "Income Personnel", "Amount", "Description"])

            # First Record: Write initial income record with description handling
            if desc == "Description":  # String comparison: Check for placeholder description
                # Empty Description: Write record with "empty" description marker
                writer.writerow([DOP, income_personnel, amount, "empty"])
            else:  # Actual Description: Write record with user-provided description
                # Complete Record: Write first income record with all data
                writer.writerow([DOP, income_personnel, amount, desc])

        # Form Reset: Clear all entry fields after successful file creation
        self.DOP_income.delete(0, 'end')  # Entry clearing: Remove date input
        self.income_personnel_entry.delete(0, 'end')  # Entry clearing: Remove personnel input
        self.amount_entry.delete(0, 'end')  # Entry clearing: Remove amount input
        self.desc_entry_income.delete(0, 'end')  # Entry clearing: Remove description input

        # Interface Finalisation: Process form clearing completion
        self.root.update_idletasks()  # GUI update: Complete file creation process

    def add_expense(self):  # Method: Create and display expense entry form interface
        """
        Method to create and display the expense entry form interface.

        This method handles expense entry form creation by:
        1. Processing GUI updates and creating modal popup window
        2. Applying appropriate theme styling based on user preference
        3. Creating input fields for all expense record components including receipt number
        4. Adding placeholder text and validation indicators
        5. Setting up submit and cancel buttons with keyboard shortcuts
        6. Registering all widgets with theme management system

        The method uses popup windows, form creation, and user interaction
        to provide comprehensive expense entry capabilities.
        """
        # Interface Preparation: Process any pending GUI updates
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Expense Form Window: Create modal popup for expense data entry
        self.expense_window = tk.Toplevel(self.root)  # Toplevel widget: Expense entry window
        self.expense_window.title("Expense")  # String: Window title for expense form
        self.expense_window.geometry("900x550")  # String: Window dimensions matching income form #v2.0 changes Increased window width to accomodate longer descriptions
        self.expense_window.configure(bg="#02066F")  # Hex colour: Base background colour

        # Window Behaviour: Make non-resizable for consistent layout
        self.expense_window.resizable(False, False)  # Boolean tuple: Disable window resizing

        # Theme Application: Apply conditional background based on user settings
        if self.dark_mode:  # Boolean: Check if dark theme is enabled
            self.expense_window.configure(bg="#000000")  # Hex colour: Dark mode background
        else:  # Light theme handling
            self.expense_window.configure(bg="#02066F")  # Hex colour: Light mode background

        # Form Title: Create heading for expense entry form
        self.add_expense_title = tk.Label(self.expense_window, text="Add Expense",
                                          font=("Arial", 20), bg="#02066F", fg="white")
        # Title Positioning: Centre horizontally at top of form
        self.add_expense_title.place(relx=0.5, y=30, anchor='center')
        # Widget Registration: Add title to theme management system
        self.add_widget('bluebg', 'labels', self.add_expense_title)

        # Receipt Number Label: Create label for receipt number input field
        self.add_receipt_number = tk.Label(self.expense_window, text="Receipt Number:",
                                           font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Right-aligned for form consistency
        self.add_receipt_number.place(relx=0.21, y=80, anchor='e') #v2.0 changes sorted to adjust to new window size
        # Theme Management: Register receipt label for colour updates
        self.add_widget('bluebg', 'labels', self.add_receipt_number)

        # Receipt Number Entry: Create input field for receipt number
        self.receipt_number_entry = tk.Entry(self.expense_window, font=('Arial', 15),
                                             width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to new window size
        # Entry Positioning: Left-aligned adjacent to label
        self.receipt_number_entry.place(relx=0.22, y=80, anchor='w') #v2.0 changes sorted to adjust to new window size
        # Placeholder Text: Add receipt number guidance
        self.add_disappearing_text(self.receipt_number_entry, "Receipt Number")
        # Widget Registration: Add receipt entry to theme system
        self.add_widget('bluebg', 'entries', self.receipt_number_entry)

        # Date Label: Create label for date of payment input field
        self.add_DOP = tk.Label(self.expense_window, text="Date of Payment*:",
                                font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Maintain consistent right alignment
        self.add_DOP.place(relx=0.21, y=130, anchor='e') #v2.0 changes sorted to adjust to new window size
        # Theme Management: Register date label for styling
        self.add_widget('bluebg', 'labels', self.add_DOP)

        # Date Entry: Create input field for date of payment
        self.DOP_expense = tk.Entry(self.expense_window, font=('Arial', 15),
                                    width=63, bg="white", fg="black")
        # Entry Positioning: Left-aligned with consistent spacing
        self.DOP_expense.place(relx=0.22, y=130, anchor='w') #v2.0 changes sorted to adjust to new window size
        # Placeholder Text: Add date format guidance
        self.add_disappearing_text(self.DOP_expense, "DD/MM/YYYY")
        # Widget Registration: Add date entry to theme system
        self.add_widget('bluebg', 'entries', self.DOP_expense)

        # Personnel Label: Create label for expense location input field
        self.add_expense_personnel = tk.Label(self.expense_window, text="Expense Personnel*:",
                                              font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Continue consistent right alignment pattern
        self.add_expense_personnel.place(relx=0.21, y=180, anchor='e') #v2.0 changes sorted to adjust to new window size
        # Theme Management: Register personnel label for colour updates
        self.add_widget('bluebg', 'labels', self.add_expense_personnel)

        # Personnel Entry: Create input field for expense location information
        self.expense_personnel_entry = tk.Entry(self.expense_window, font=('Arial', 15),
                                                width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to new window size
        # Entry Positioning: Left-aligned with form spacing consistency
        self.expense_personnel_entry.place(relx=0.22, y=180, anchor='w') #v2.0 changes sorted to adjust to new window size
        # Placeholder Text: Add helpful guidance for expense location
        self.add_disappearing_text(self.expense_personnel_entry, "Where did you spend it?")
        # Widget Registration: Add personnel entry to theme system
        self.add_widget('bluebg', 'entries', self.expense_personnel_entry)

        # Amount Label: Create label for expense amount input field
        self.add_amount = tk.Label(self.expense_window, text="Amount*:",
                                   font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Maintain form alignment consistency
        self.add_amount.place(relx=0.21, y=230, anchor='e') #v2.0 changes sorted to adjust to new window size
        # Theme Management: Register amount label for styling
        self.add_widget('bluebg', 'labels', self.add_amount)

        # Amount Entry: Create input field for expense amount value
        self.amount_entry = tk.Entry(self.expense_window, font=('Arial', 15),
                                     width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to new window size
        # Entry Positioning: Left-aligned with consistent form spacing
        self.amount_entry.place(relx=0.22, y=230, anchor='w') #v2.0 changes sorted to adjust to new window size
        # Placeholder Text: Add amount input guidance
        self.add_disappearing_text(self.amount_entry, "Amount")
        # Widget Registration: Add amount entry to theme system
        self.add_widget('bluebg', 'entries', self.amount_entry)

        # Description Label: Create label for optional description field
        self.add_description = tk.Label(self.expense_window, text="Description:",
                                        font=("Arial", 15), bg="#02066F", fg="white")
        # Label Positioning: Continue form alignment pattern
        self.add_description.place(relx=0.21, y=280, anchor='e') #v2.0 changes sorted to adjust to new window size
        # Theme Management: Register description label for colour updates
        self.add_widget('bluebg', 'labels', self.add_description)

        # Description Entry: Create input field for optional expense description
        self.desc_entry_expense = tk.Entry(self.expense_window, font=('Arial', 15),
                                           width=63, bg="white", fg="black") #v2.0 changes Increased width to adjust to new window size
        # Entry Positioning: Left-aligned with consistent form spacing
        self.desc_entry_expense.place(relx=0.22, y=280, anchor='w') #v2.0 changes sorted to adjust to new window size
        # Placeholder Text: Add description guidance
        self.add_disappearing_text(self.desc_entry_expense, "Description")
        # Widget Registration: Add description entry to theme system
        self.add_widget('bluebg', 'entries', self.desc_entry_expense)

        # Required Fields Notice: Create informational label about required fields
        self.required_fields_expense = tk.Label(self.expense_window,
                                                text="* indicates required fields",
                                                font=("Arial", 10), bg="#02066F", fg="white")
        # Notice Positioning: Centre below form fields for visibility
        self.required_fields_expense.place(relx=0.5, y=320, anchor='center')
        # Widget Registration: Add notice to theme management system
        self.add_widget('bluebg', 'labels', self.required_fields_expense)

        # Cancel Button: Create button to close form without saving
        self.cancel_expense = tk.Button(self.expense_window, text="Cancel",
                                        font=("Arial", 15), bg="#000000", fg="white",
                                        command=self.expense_window.destroy,
                                        width=10, height=2, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Left side of button area
        self.cancel_expense.place(relx=0.3, y=380, anchor='center')

        # Submit Button: Create button to validate and save expense entry
        self.submit_expense = tk.Button(self.expense_window, text="Save",
                                        font=("Arial", 15), bg="#000000", fg="white",
                                        command=self.log_expense, width=10, height=2, cursor="hand2")#v1.9 changes added in cursor change
        # Button Positioning: Right side of button area
        self.submit_expense.place(relx=0.7, y=380, anchor='center')

        # Keyboard Shortcuts: Set up Enter key for form submission
        self.expense_window.unbind('<Return>')  # Event cleanup: Remove existing Enter bindings
        # Event Binding: Make Enter key trigger submit button
        self.expense_window.bind('<Return>', lambda event: self.submit_expense.invoke())

        # Visual Finalisation: Apply current theme to all form elements
        self.apply_theme()  # Method call: Update widget colours based on theme

        # Final Update: Process form creation completion
        self.root.update_idletasks()  # GUI update: Complete expense form interface

    def log_expense(self):  # Method: Validate and process expense entry data
        """
        Method to validate expense form data and save to file.

        This method handles expense logging by:
        1. Processing GUI updates and collecting form data
        2. Validating receipt number format and length constraints
        3. Validating date format and range constraints
        4. Validating amount format, numerical limits, and decimal precision
        5. Checking all required fields are completed properly
        6. Saving valid data and providing appropriate user feedback
        7. Refreshing interface and closing form window

        The method uses comprehensive data validation, file operations, and user feedback
        to provide secure and reliable expense data processing.
        """
        # Interface Update: Process any pending GUI changes
        self.root.update_idletasks()  # GUI update: Complete interface operations

        # Form Data Collection: Get values from all expense entry fields
        Receipt_num = self.receipt_number_entry.get()  # String: Receipt number from entry field
        DOP = self.DOP_expense.get()  # String: Date of purchase from entry field
        Personnel = self.expense_personnel_entry.get()  # String: Expense location from entry field
        Amount = self.amount_entry.get()  # String: Expense amount from entry field
        Description = self.desc_entry_expense.get()  # String: Expense description from entry field

        # Receipt Number Validation: Check format and length requirements
        # Boolean logic: Verify all characters are digits AND length is within acceptable range
        if Receipt_num != "Receipt Number":  # Boolean: Check if receipt field is empty # v1.8 changes: Make sure the receipt field is not empty before actually checking if it is valid
            if not (Receipt_num.isdigit() and 5 <= len(Receipt_num) <= 12):
                # Receipt Error: Display specific validation message for receipt format
                messagebox.showerror(title="Error",
                                 message="Receipt number must be 5 to 12 digits long", parent=self.expense_window)
                return  # Early return: Exit method without saving if receipt invalid

        # Date Validation: Validate date format and range constraints
        try:  # Exception handling: Attempt date parsing and validation
            # Date Format Parsing: Convert string to datetime object for validation
            # Strict format requirement: DD/MM/YYYY pattern enforcement
            entered_date = datetime.strptime(DOP, "%d/%m/%Y")  # Datetime: Parsed date object

            # Future Date Check: Prevent future date entries for expense records
            if entered_date > datetime.today():  # Boolean: Future date validation
                raise ValueError("Date in future")  # Exception: Invalid future date error

            # Historical Range Check: Ensure reasonable historical date boundaries
            if entered_date.year < 1950:  # Integer: Year boundary validation
                raise ValueError("Year too early")  # Exception: Date too historical error

        # Date Error Handling: Manage date parsing and validation exceptions
        except Exception:
            # User Error Message: Comprehensive date validation requirements
            messagebox.showerror(title="Error",
                                 message="Date must be in DD/MM/YYYY format, not in the future and after 1950",
                                 parent=self.expense_window)
            return  # Early return: Exit method without saving if date invalid

        # v1.4 Changes

        try:  # Exception handling: Attempt personnel name validation
            if len(Personnel) > 30:  # Boolean: Personnel name too long
                raise ValueError("Personnel too long")  # Exception: Personnel name too long

        except ValueError:
            # User Error Message: Comprehensive date validation requirements
            messagebox.showerror(title="Error",
                                 message="Personnel name too long", parent=self.expense_window)
            return  # Early return: Exit method without saving

        # Amount Validation: Validate numerical format, range, and precision constraints
        try:  # Exception handling: Attempt amount parsing and validation
            if '+' in Amount:  # Check fo symbols #v1.7
                raise ValueError("Symbols")  # Exception: No symbolsamount - #v1.7
            # Numeric Conversion: Parse string to float for numerical validation
            amount_value = float(Amount)  # Float: Numeric representation of expense amount

            if amount_value < 0:  # Numeric comparison: Negative amount validation - #v1.7
                raise ValueError("Negative amount")  # Exception: Invalid negative amount - #v1.7
            if amount_value == 0:  # Numeric comparison: Zero amount validation #v1.7
                raise ValueError("Zero amount")  # Exception: Invalid zero amount - #v1.7

            # Maximum Value Check: Enforce upper limit constraint for reasonable expenses
            if amount_value >= 10000000:  # Numeric comparison: Maximum amount validation
                raise ValueError("Amount too large")  # Exception: Amount exceeds reasonable limit

            # Decimal Precision Validation: Check decimal place formatting
            parts = Amount.split('.')  # List: Amount components split by decimal point

            # Precision Check: Ensure maximum two decimal places for currency format
            if len(parts) == 2 and len(parts[1]) > 2:  # Boolean: Decimal places validation
                raise ValueError("Too many decimal places")  # Exception: Excessive decimal precision

            # Format Integrity Check: Ensure single decimal point in amount
            if len(parts) > 2:  # Integer: Multiple decimal points validation
                raise ValueError("Invalid number format")  # Exception: Malformed number format

        # Amount Error Handling: Manage numeric validation exceptions
        except ValueError:
            # Detailed Error Message: Comprehensive amount validation requirements
            messagebox.showerror(title="Error",
                                 message="Amount must be a positive number less than 10,000,000 and up to 2 decimal places",
                                 parent=self.expense_window)
            return  # Early return: Exit method without saving if amount invalid

        # v2.0 changes: Add in description character limitations
        try:
            if len(Description) > 50:  # Boolean: Description too long
                raise ValueError("Description too long")  # Exception: Description too long
        except ValueError:
            # User Error Message: Comprehensive date validation requirements
            messagebox.showerror(title="Error",
                                 message="Description too long", parent=self.expense_window)
            return  # Early return: Exit method without saving

        # Required Fields Validation: Check all mandatory fields are completed
        # Placeholder Text Check: Verify fields don't contain default placeholder text
        if (DOP == "DD/MM/YYYY" or Personnel == "Where did you spend it?" or Amount == "Amount"):
            # Required Fields Error: Display message for incomplete form submission
            messagebox.showerror("Error", "Please fill in all required fields.", parent=self.expense_window)
        else:  # Validation Success: All validation checks passed successfully
            # Data Persistence: Save validated expense data to user's file
            self.save_expense()  # Method call: Write expense data to CSV file

            # Interface Update: Refresh current page to display new expense data
            self.refresh_page()  # Method call: Reload current page content

            # Window Cleanup: Close expense entry form window
            self.expense_window.destroy()  # Widget destruction: Remove form interface

    def save_expense(self):
        """
        Main method to save expense data to a CSV file.

        This method handles the complete expense logging process by:
        1. Retrieving user input from GUI controls
        2. Creating or appending to a user-specific CSV file
        3. Validating and processing the description field
        4. Clearing input fields after successful save

        The method uses appropriate data validation and file handling
        to ensure data integrity and user experience consistency.
        """
        # Update GUI to ensure all pending operations are processed
        # This prevents GUI freezing during file operations
        self.root.update_idletasks()

        # Data Collection: Retrieve all expense data from GUI entry widgets
        # Using string data type for all inputs as they come from tkinter Entry widgets
        Receipt_num = self.receipt_number_entry.get()  # String: Receipt identifier
        DOP = self.DOP_expense.get()  # String: Date of Purchase
        Personnel = self.expense_personnel_entry.get()  # String: Personnel name
        Amount = self.amount_entry.get()  # String: Expense amount (will be stored as text)
        Description = self.desc_entry_expense.get()  # String: Expense description

        # File Management: Create user-specific filename using string concatenation
        # This implements data structure organisation by separating user data
        username = self.username  # String: Current logged-in username
        filename = username + "_expense.csv"  # String: User-specific CSV filename

        # Control Structure: File existence validation using conditional logic
        # This branching structure determines whether to create new file or append
        if not os.path.exists(filename):
            # File doesn't exist - create new file with headers and first entry
            # Delegates to specialised method for file creation
            self.create_file_expense(filename, Receipt_num, DOP, Personnel, Amount, Description)
        else:
            # File exists - append new expense record to existing file
            # File I/O: Open file in append mode with proper CSV handling
            with open(filename, "a", newline="") as f:
                writer = csv.writer(f)  # CSV writer object for structured data output

                # v1.8 Changes: Add conditional logic to handle empty description as well as receipt number

                # Data Validation: Check if description is placeholder text
                # This conditional structure handles default/empty description cases
                if Description == "Description" and Receipt_num == "Receipt Number":
                    # Replace placeholder with meaningful empty indicator
                    writer.writerow(["empty", DOP, Personnel, Amount, "empty"])
                    # User Feedback: Success notification via GUI messagebox
                    messagebox.showinfo(title="Success", message="Expense successfully logged",
                                        parent=self.expense_window)

                elif Description == "Description" and Receipt_num != "Receipt Number":
                    # Replace placeholder with meaningful empty indicator
                    writer.writerow([Receipt_num, DOP, Personnel, Amount, "empty"])
                    # User Feedback: Success notification via GUI messagebox
                    messagebox.showinfo(title="Success", message="Expense successfully logged", parent=self.expense_window)

                elif Description != "Description" and Receipt_num == "Receipt Number":
                    # Replace placeholder with meaningful empty indicator
                    writer.writerow(["empty", DOP, Personnel, Amount, Description])
                    # User Feedback: Success notification via GUI messagebox
                    messagebox.showinfo(title="Success", message="Expense successfully logged",
                                        parent=self.expense_window)

                else:
                    # Valid description provided - save complete record
                    writer.writerow([Receipt_num, DOP, Personnel, Amount, Description])
                    # User Feedback: Success notification for complete entry
                    messagebox.showinfo(title="Success", message="Expense successfully logged",
                                        parent=self.expense_window)

            # GUI Maintenance: Clear all input fields after successful save
            # This loop-like clearing process resets the form for next entry
            self.receipt_number_entry.delete(0, 'end')  # Clear receipt number field
            self.DOP_expense.delete(0, 'end')  # Clear date field
            self.expense_personnel_entry.delete(0, 'end')  # Clear personnel field
            self.amount_entry.delete(0, 'end')  # Clear amount field
            self.desc_entry_expense.delete(0, 'end')  # Clear description field

            # Final GUI update to reflect all changes
            self.root.update_idletasks()

    def create_file_expense(self, filename, Receipt_num, DOP, Personnel, Amount, Description):
        """
        SpecialiSed method for creating new expense CSV files with proper headers.

        Parameters:
        - filename (str): The CSV filename to create
        - Receipt_num (str): Receipt number for the first entry
        - DOP (str): Date of Purchase for the first entry
        - Personnel (str): Personnel name for the first entry
        - Amount (str): Expense amount for the first entry
        - Description (str): Expense description for the first entry

        This method ensures consistent CSV structure by:
        1. Creating standardised column headers
        2. Adding the first data row
        3. Handling description validation
        4. Providing user feedback
        5. Clearing input fields

        Data Structure: Creates CSV with defined column structure for data integrity
        """
        # GUI responsiveness during file creation
        self.root.update_idletasks()

        # File Creation: Create new CSV file with write mode
        # Using context manager (with statement) for proper file handling
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)  # CSV writer for structured data output

            # Data Structure: Write standardised column headers
            # This array defines the data structure for all expense records
            writer.writerow(["Receipt #", "DOP", "Income Personnel", "Amount", "Description"])

            #v1.8 Changes: Add conditional logic to handle empty description as well as receipt number

            # Data Validation: Handle description field with conditional logic
            if Description == "Description" and Receipt_num == "Receipt Number":
                # Placeholder description detected - use empty indicator
                writer.writerow(['empty', DOP, Personnel, Amount, "empty"])
                # User Feedback: Notify successful creation with empty description
                messagebox.showinfo(title="Success", message="Expense successfully logged", parent=self.expense_window)

            elif Description == "Description" and Receipt_num != "Receipt Number":
                # Placeholder description detected - use empty indicator
                writer.writerow([Receipt_num, DOP, Personnel, Amount, "empty"])
                # User Feedback: Notify successful creation with empty description
                messagebox.showinfo(title="Success", message="Expense successfully logged", parent=self.expense_window)

            elif Description != "Description" and Receipt_num == "Receipt Number":
                # Placeholder description detected - use empty indicator
                writer.writerow(['empty', DOP, Personnel, Amount, Description])
                # User Feedback: Notify successful creation with empty description
                messagebox.showinfo(title="Success", message="Expense successfully logged", parent=self.expense_window)

            else:
                # Valid description provided - save complete first record
                writer.writerow([Receipt_num, DOP, Personnel, Amount, Description])
                # User Feedback: Notify successful creation with full data
                messagebox.showinfo(title="Success", message="Expense successfully logged", parent=self.expense_window)

        # GUI Maintenance: Clear input fields after file creation
        # Sequential clearing of all user input controls
        self.DOP_expense.delete(0, 'end')  # Clear date field
        self.expense_personnel_entry.delete(0, 'end')  # Clear personnel field
        self.amount_entry.delete(0, 'end')  # Clear amount field
        self.desc_entry_expense.delete(0, 'end')  # Clear description field

        # Final GUI update to ensure all changes are reflected
        self.root.update_idletasks()

    def logbook(self):
        """
        Main method to create and display the logbook page interface.

        This method handles the complete logbook page creation by:
        1. Setting up page state and clearing previous content
        2. Creating dual-pane layout for income and expense tracking
        3. Implementing pagination controls for data navigation
        4. Applying theme-based styling and responsive design
        5. Loading and displaying user financial records

        The method uses object-oriented design principles and GUI best practices
        to ensure optimal user experience and data organisation.
        """
        # Page State Management: Set current page identifier for navigation tracking
        self.current_page_name = 'logbook'  # String: Current page name for state management

        # GUI Responsiveness: Update interface to process pending operations
        self.root.update_idletasks()

        # Screen Management: Clear previous page content using method delegation
        self.clear_screen()

        # Navigation: Generate sidebar menu using specialised method
        self.sidebar_generation()

        # Pagination Configuration: Set up data display parameters
        self.items_per_page = 6  # Integer: Number of records per page (constant)
        self.current_page_expense = 0  # Integer: Current expense page index
        self.current_page_income = 0  # Integer: Current income page index

        # Data Structures: Initialise arrays for user financial data
        self.user_expense = []  # List: User expense records storage
        self.user_income = []  # List: User income records storage
        self.buttons_income = []  # List: Income button widget references
        self.buttons_expense = []  # List: Expense button widget references

        # Main Container: Create primary frame for logbook content
        # Using specific pixel dimensions for precise layout control
        self.logbook_frame = tk.Frame(self.root, width=1788, height=1080)

        # Theme Management: Apply conditional styling based on user preference
        if self.dark_mode:  # Boolean: Dark mode preference check
            self.logbook_frame.config(bg="#000000")  # Dark theme background
        else:
            self.logbook_frame.config(bg="#02066F")  # Light theme background

        # Layout Positioning: Place frame using absolute positioning
        self.logbook_frame.place(x=132, y=0, anchor='nw')

        # Page Header: Create main heading with styled text formatting
        self.logbook_heading = tk.Label(self.logbook_frame, text="Logbook",
                                        font=("Arial", 50, "bold", "underline"),
                                        bg="#02066F", fg="white")
        # Centred positioning using relative coordinates
        self.logbook_heading.place(relx=0.5, y=50, anchor='center')
        # Widget Management: Register widget for theme application
        self.add_widget('bluebg', 'labels', self.logbook_heading)

        # ========== INCOME SECTION CREATION ==========

        # Income Container: Create frame for income-related content
        self.income_frame_logbook = tk.Frame(self.logbook_frame, bg="#FFFFFF",
                                             width=832, height=900)

        # Theme Application: Conditional styling for income frame
        if self.dark_mode:
            self.income_frame_logbook.config(bg="#000000")  # Dark mode styling
        else:
            self.income_frame_logbook.config(bg="#FFFFFF")  # Light mode styling

        # Positioning: Place income frame on right side of layout
        self.income_frame_logbook.place(relx=0.51, y=140, anchor='nw')

        # Income Header: Create section heading with appropriate styling
        self.income_heading = tk.Label(self.income_frame_logbook, text="Income",
                                       font=("Arial", 30, "underline"),
                                       bg="#FFFFFF", fg="black")
        # Centred positioning within income frame
        self.income_heading.place(relx=0.5, y=23, anchor='center')
        # Widget Registration: Add to theme management system
        self.add_widget('whitebg', 'labels', self.income_heading)

        # Income Button Container: Frame for income record buttons
        self.button_frame_income = tk.Frame(self.income_frame_logbook, bg="#FFFFFF",
                                            width=832, height=846)

        # Theme Consistency: Apply conditional styling
        if self.dark_mode:
            self.button_frame_income.config(bg="#000000")
        else:
            self.button_frame_income.config(bg="#FFFFFF")

        # Layout: Position button frame within income section
        self.button_frame_income.place(relx=0, rely=0.06, anchor='nw')

        # Income Navigation Container: Frame for pagination controls
        self.nav_buttons_income = tk.Frame(self.income_frame_logbook, bg="#FFFFFF",
                                           width=750, height=130)

        # Theme Application: Conditional background styling
        if self.dark_mode:
            self.nav_buttons_income.config(bg="#000000")
        else:
            self.nav_buttons_income.config(bg="#FFFFFF")

        # Positioning: Place navigation at bottom of income section
        self.nav_buttons_income.place(relx=0.05, y=820, anchor='w')

        # Previous Button: Navigation control for income pagination
        self.prev_button_income = tk.Button(self.nav_buttons_income,
                                            image=self.previous_logo,
                                            command=self.previous_page_income,
                                            relief='flat', width=110, height=110, cursor="hand2")#v1.9 changes added in cursor change
        # Centred positioning within navigation frame
        self.prev_button_income.place(relx=0.25, rely=0.5, anchor='center')
        # Widget Management: Register for theme application
        self.add_widget('whitebg', 'buttons', self.prev_button_income)

        # Next Button: Forward navigation control for income pagination
        self.next_button_income = tk.Button(self.nav_buttons_income,
                                            image=self.next_logo,
                                            command=self.next_page_income,
                                            relief='flat', width=110, height=110, cursor="hand2")#v1.9 changes added in cursor change
        # Positioning: Right side of navigation frame
        self.next_button_income.place(relx=0.75, rely=0.5, anchor='center')
        # Widget Registration: Add to theme system
        self.add_widget('whitebg', 'buttons', self.next_button_income)

        # Pagination Calculation: Initialise income page counter
        self.total_pages_income = 0  # Integer: Total number of income pages

        # Data Loading: Load income records using specialised method
        self.buttons_income_list()

        # Mathematical Calculation: Determine total pages based on data volume
        # Using ceiling division to ensure all records are accommodated
        self.total_pages_income = math.ceil(len(self.user_income) / self.items_per_page) if self.user_income else 1

        # Button Generation: Create income record display buttons using iteration
        for i in range(self.items_per_page):  # Loop: Create buttons for each page slot
            # Button Creation: Individual income record button with lambda command binding. This has been put in place to allow the creation of buttons tha have their texts sorted as variables
            self.btn_income = tk.Button(self.button_frame_income, text='',
                                        font=('Arial', 25), width=42, height=2,
                                        bg='#b0b1cb', state='disabled', relief='flat',
                                        command=lambda i=i: self.show_income_details(i), cursor="hand2")#v1.9 changes added in cursor change
            # Grid Layout: Position button in sequential rows
            self.btn_income.grid(row=i, column=0, padx=10, pady=5)
            # Array Management: Store button reference for later manipulation
            self.buttons_income.append(self.btn_income)

        # ========== EXPENSE SECTION CREATION ==========

        # Expense Container: Create frame for expense-related content
        self.expense_frame_logbook = tk.Frame(self.logbook_frame, bg="#FFFFFF",
                                              width=832, height=900)

        # Theme Management: Conditional styling for expense frame
        if self.dark_mode:
            self.expense_frame_logbook.config(bg="#000000")  # Dark theme
        else:
            self.expense_frame_logbook.config(bg="#FFFFFF")  # Light theme

        # Layout Positioning: Place expense frame on left side
        self.expense_frame_logbook.place(relx=0.49, y=140, anchor='ne')

        # Expense Header: Section heading with consistent styling
        self.expense_heading = tk.Label(self.expense_frame_logbook, text="Expense",
                                        font=("Arial", 30, "underline"),
                                        bg="#FFFFFF", fg="black")
        # Centred positioning within expense frame
        self.expense_heading.place(relx=0.5, y=23, anchor='center')
        # Widget Management: Register for theme system
        self.add_widget('whitebg', 'labels', self.expense_heading)

        # Expense Button Container: Frame for expense record buttons
        self.button_frame_expense = tk.Frame(self.expense_frame_logbook, bg="#FFFFFF",
                                             width=832, height=846)

        # Theme Consistency: Apply conditional background
        if self.dark_mode:
            self.button_frame_expense.config(bg="#000000")
        else:
            self.button_frame_expense.config(bg="#FFFFFF")

        # Positioning: Place within expense section
        self.button_frame_expense.place(relx=0, rely=0.06, anchor='nw')

        # Expense Navigation Container: Frame for pagination controls
        self.nav_buttons_expense = tk.Frame(self.expense_frame_logbook, bg="#FFFFFF",
                                            width=750, height=130)

        # Theme Application: Conditional styling
        if self.dark_mode:
            self.nav_buttons_expense.config(bg="#000000")
        else:
            self.nav_buttons_expense.config(bg="#FFFFFF")

        # Layout: Position at bottom of expense section
        self.nav_buttons_expense.place(relx=0.05, y=820, anchor='w')

        # Pagination Setup: Initialise expense page counter
        self.total_pages_expense = 0  # Integer: Total expense pages

        # Data Loading: Load expense records using specialised method
        self.buttons_expense_list()

        # Mathematical Calculation: Calculate total pages for expense data
        # Using conditional expression to handle empty data gracefully
        self.total_pages_expense = math.ceil(len(self.user_expense) / self.items_per_page) if self.user_expense else 1

        # Button Creation: Generate expense record display buttons
        for i in range(self.items_per_page):  # Iteration: Create buttons for page slots
            # Individual Button: Expense record display with event binding This has been put in place to allow for the display of the expense details which will be variables when assigned
            self.btn = tk.Button(self.button_frame_expense, text='',
                                 font=('Arial', 25), width=42, height=2,
                                 bg='#b0b1cb', state='disabled', relief='flat',
                                 command=lambda i=i: self.show_expense_details(i), cursor="hand2")#v1.9 changes added in cursor change
            # Grid Positioning: Sequential row placement
            self.btn.grid(row=i, column=0, padx=10, pady=5)
            # Data Structure: Store button reference in array
            self.buttons_expense.append(self.btn)

        # Expense Navigation: Previous page button
        self.prev_button_expense = tk.Button(self.nav_buttons_expense,
                                             image=self.previous_logo,
                                             command=self.previous_page_expense,
                                             relief='flat', cursor="hand2")#v1.9 changes added in cursor change
        # Positioning: Left side of navigation
        self.prev_button_expense.place(relx=0.25, rely=0.5, anchor='center')
        # Widget Registration: Add to theme management
        self.add_widget('whitebg', 'buttons', self.prev_button_expense)

        # Expense Navigation: Next page button
        self.next_button_expense = tk.Button(self.nav_buttons_expense,
                                             image=self.next_logo,
                                             command=self.next_page_expense,
                                             relief='flat', cursor="hand2")#v1.9 changes added in cursor change
        # Positioning: Right side of navigation
        self.next_button_expense.place(relx=0.75, rely=0.5, anchor='center')
        # Widget Management: Register for theme application
        self.add_widget('whitebg', 'buttons', self.next_button_expense)

        # Final GUI Update: Process all pending interface operations
        self.root.update_idletasks()

        # Data Display: Update button content with current page data
        self.update_buttons_expense()  # Method call: Load expense button content
        self.update_buttons_income()  # Method call: Load income button content

        self.root.unbind('<Escape>')  # v1.6 change: Unbind escape key
        self.root.bind('<Escape>', lambda event: self.main_window())  # v1.6 change: Bind escape key to log_out function

        # Theme Application: Apply current theme settings to all widgets
        self.apply_theme()  # Method call: Finalise visual styling

    def buttons_expense_list(self):
        """
        Method to load and populate expense data from user's CSV file.

        This method handles the complete expense data loading process by:
        1. Constructing user-specific filename using string concatenation
        2. Reading CSV data with proper error handling and validation
        3. Parsing each row and extracting expense record fields
        4. Building structured data dictionary for each expense entry
        5. Storing all expense records in the user_expense array

        The method uses file I/O operations, exception handling, and data structures
        to ensure reliable data loading and application stability.
        """
        # GUI Responsiveness: Update interface to process pending operations
        self.root.update_idletasks()

        # User Identification: Retrieve current user's username for file access
        username = self.username  # String: Current logged-in username

        # File Management: Construct user-specific expense filename using concatenation
        filename = username + "_expense.csv"  # String: User's expense CSV file

        # File Existence Check: Conditional logic to verify file availability
        if os.path.exists(filename):  # Boolean: File existence validation
            try:
                # File I/O: Open CSV file in read mode with proper newline handling
                with open(filename, "r", newline='') as f:
                    # CSV Processing: Create reader object for structured data parsing
                    reader = csv.reader(f)  # CSV reader object for row iteration
                    row_count = 0  # Integer: Counter for tracking row position

                    # Data Iteration: Loop through each row in the CSV file
                    for row in reader:  # List: Current row data from CSV
                        row_count += 1  # Arithmetic: Increment row counter

                        # Header Skip: Conditional logic to bypass CSV header row
                        if row_count == 1:
                            continue  # Control structure: Skip first row (headers)

                        # Data Validation: Ensure row contains sufficient columns
                        if len(row) >= 4:  # Integer comparison: Minimum column requirement
                            # Data Extraction: Parse individual expense record fields
                            receipt = row[0]  # String: Receipt number from first column
                            dop = row[1]  # String: Date of Purchase from second column
                            personnel = row[2]  # String: Personnel name from third column
                            amount = row[3]  # String: Expense amount from fourth column
                            description = row[4]  # String: Expense description from fifth column

                            # Data Structure: Create dictionary object for expense record
                            # Using key-value pairs for organised data storage
                            self.user_expense.append({
                                "Receipt #": receipt,  # Dictionary entry: Receipt identifier
                                "DOP": dop,  # Dictionary entry: Date of purchase
                                "Personnel": personnel,  # Dictionary entry: Personnel information
                                "Amount": amount,  # Dictionary entry: Expense amount
                                "Description": description  # Dictionary entry: Expense description
                            })
            # Exception Handling: Catch and handle file reading errors gracefully
            except Exception as e:
                # Error Reporting: Display error message for debugging purposes
                print(f"Error reading expense file: {e}")  # String formatting: Error output

        # Final GUI Update: Process any remaining interface operations
        self.root.update_idletasks()

    def buttons_income_list(self):
        """
        Method to load and populate income data from user's CSV file.

        This method handles the complete income data loading process by:
        1. Building user-specific filename through string operations
        2. Reading CSV data with comprehensive error handling
        3. Parsing each data row and extracting income fields
        4. Creating structured dictionary objects for income records
        5. Populating the user_income array with parsed data

        The method employs file operations, data validation, and structured storage
        to ensure reliable income data management and system integrity.
        """
        # GUI Management: Update interface for responsive user experience
        self.root.update_idletasks()

        # User Context: Retrieve username for personalised file access
        username = self.username  # String: Current user identifier

        # Filename Construction: Build user-specific income CSV filename
        filename = username + "_income.csv"  # String: Personalised income file

        # File Validation: Check if user's income file exists
        if os.path.exists(filename):  # Boolean: File existence verification
            try:
                # File Access: Open income CSV with appropriate read permissions
                with open(filename, "r", newline='') as f:
                    # CSV Reader: Create structured data parser
                    reader = csv.reader(f)  # CSV reader for row-by-row processing
                    row_count = 0  # Integer: Row position tracker

                    # Row Processing: Iterate through all CSV rows
                    for row in reader:  # List: Individual row data
                        row_count += 1  # Arithmetic: Increment position counter

                        # Header Exclusion: Skip CSV header row using conditional logic
                        if row_count == 1:
                            continue  # Control flow: Bypass header processing

                        # Column Validation: Ensure adequate data columns exist
                        if len(row) >= 4:  # Integer comparison: Minimum column check
                            # Field Extraction: Parse income record components
                            DOP = row[0]  # String: Date of Purchase from first column
                            personnel = row[1]  # String: Personnel information from second column
                            amount = row[2]  # String: Income amount from third column
                            description = row[3]  # String: Income description from fourth column

                            # Data Organisation: Build structured income record dictionary
                            # Using key-value mapping for logical data organisation
                            self.user_income.append({
                                "DOP": DOP,  # Dictionary field: Date of purchase
                                "Personnel": personnel,  # Dictionary field: Personnel details
                                "Amount": amount,  # Dictionary field: Income amount
                                "Description": description  # Dictionary field: Income description
                            })
            # Error Management: Handle file reading exceptions professionally
            except Exception as e:
                # Debug Output: Provide error information for troubleshooting
                print(f"Error reading income file: {e}")  # Formatted string: Error message

        # Interface Update: Finalise GUI processing
        self.root.update_idletasks()

    def update_buttons_expense(self):
        """
        Method to refresh expense button display with current page data.

        This method manages the expense button interface by:
        1. Calculating current page data indices using mathematical operations
        2. Iterating through button widgets and updating content
        3. Applying conditional formatting based on data availability
        4. Managing button states and theme-based styling
        5. Controlling navigation button accessibility

        The method uses array indexing, string formatting, and conditional logic
        to maintain synchronised data display and user interaction capabilities.
        """
        # GUI Processing: Update interface for smooth user experience
        self.root.update_idletasks()

        # Index Calculation: Determine starting position for current page data
        # Using arithmetic multiplication to calculate page offset
        start_index = self.current_page_expense * self.items_per_page  # Integer: Page start position

        # Button Population: Iterate through expense button array
        for i, btn in enumerate(self.buttons_expense):  # Tuple unpacking: Index and button widget
            # Data Availability Check: Conditional logic for record display
            if start_index + i < len(self.user_expense):  # Boolean: Data existence validation
                # Record Retrieval: Access specific expense record using array indexing
                record_index = self.user_expense[start_index + i]  # Dictionary: Current expense record

                # Text Formatting: Create button display text using string formatting
                button_text = f'{record_index["Personnel"]} - ${record_index["Amount"]}'  # Formatted string

                # Button Configuration: Update button text and enable interaction
                btn.config(text=button_text, state="normal")  # Widget configuration: Text and state

                # Theme Application: Apply dark mode styling conditionally
                if self.dark_mode:  # Boolean: Theme preference check
                    # Dark Mode Styling: Apply highlight formatting for visibility
                    btn.config(highlightbackground="#FFFFFF", highlightthickness=1)
            else:
                # Empty Slot Handling: Configure button for no data display
                btn.config(text='', state='disabled')  # Widget state: Empty and disabled

        # Navigation Control: Manage previous button accessibility
        # Using conditional expression for state determination
        self.prev_button_expense.config(state='normal' if self.current_page_expense > 0 else 'disabled')

        # Navigation Control: Manage next button accessibility
        # Using boolean logic to determine navigation availability
        self.next_button_expense.config(
            state='normal' if self.current_page_expense < self.total_pages_expense - 1 else 'disabled')

        # Final Update: Process remaining GUI operations
        self.root.update_idletasks()

    def update_buttons_income(self):
        """
        Method to refresh income button display with current page data.

        This method manages the income button interface by:
        1. Computing current page starting index through mathematical calculations
        2. Processing button array and updating display content
        3. Implementing conditional formatting for data presentation
        4. Managing widget states and visual styling
        5. Controlling pagination navigation button states

        The method employs enumeration, string manipulation, and conditional structures
        to maintain consistent data presentation and interactive functionality.
        """
        # Interface Management: Update GUI for responsive interaction
        self.root.update_idletasks()

        # Page Calculation: Determine data starting position for current page
        # Mathematical operation: page number multiplied by items per page
        start_index = self.current_page_income * self.items_per_page  # Integer: Current page start

        # Button Processing: Iterate through income button collection
        for i, btn_income in enumerate(self.buttons_income):  # Enumeration: Index and button object
            # Record Validation: Check if data exists for current button position
            if start_index + i < len(self.user_income):  # Comparison: Data boundary check
                # Data Access: Retrieve specific income record using calculated index
                record_index = self.user_income[start_index + i]  # Dictionary: Current income record

                # Display Formatting: Create formatted button text using string interpolation
                button_text = f'{record_index["Personnel"]} - ${record_index["Amount"]}'  # String: Formatted display text

                # Widget Update: Configure button with data and enable user interaction
                btn_income.config(text=button_text, state='normal')  # Configuration: Text content and active state

                # Theme Handling: Apply conditional dark mode styling
                if self.dark_mode:  # Boolean: Dark theme preference validation
                    # Visual Enhancement: Apply highlight styling for dark mode visibility
                    btn_income.config(highlightbackground="#FFFFFF", highlightthickness=1)
            else:
                # No Data Handling: Configure button for empty data slot
                btn_income.config(text='', state='disabled')  # Widget state: Empty and inactive

        # Previous Navigation: Control previous page button based on current position
        # Conditional expression: Enable if not on first page, disable otherwise
        self.prev_button_income.config(state='normal' if self.current_page_income > 0 else 'disabled')

        # Next Navigation: Control next page button based on available pages
        # Boolean logic: Enable if more pages exist, disable at last page
        self.next_button_income.config(
            state='normal' if self.current_page_income < self.total_pages_income - 1 else 'disabled')

        # Interface Finalisation: Complete GUI processing cycle
        self.root.update_idletasks()

    def next_page_expense(self):
        """
        Navigation method to advance to the next expense page.

        This method handles forward pagination by:
        1. Validating navigation boundaries using conditional logic
        2. Incrementing current page counter with arithmetic operations
        3. Triggering button display refresh through method delegation

        The method uses boundary checking and state management
        to ensure controlled pagination within available data range.
        """
        # Boundary Validation: Check if next page is available
        if self.current_page_expense < self.total_pages_expense - 1:  # Boolean: Forward navigation check
            # Page Advancement: Increment current page using arithmetic operation
            self.current_page_expense += 1  # Integer increment: Move to next page

            # Display Update: Refresh button content for new page
            self.update_buttons_expense()  # Method call: Update expense button display

    def previous_page_expense(self):
        """
        Navigation method to return to the previous expense page.

        This method handles backward pagination by:
        1. Performing boundary validation using comparison operations
        2. Decrementing page counter through arithmetic manipulation
        3. Refreshing display content via method invocation

        The method employs conditional checking and state modification
        to provide controlled backward navigation within data boundaries.
        """
        # Boundary Check: Validate backward navigation possibility
        if self.current_page_expense > 0:  # Boolean: Previous page availability check
            # Page Regression: Decrease current page using arithmetic operation
            self.current_page_expense -= 1  # Integer decrement: Move to previous page

            # Content Refresh: Update expense button display for current page
            self.update_buttons_expense()  # Method invocation: Refresh expense display

    def next_page_income(self):
        """
        Navigation method to progress to the next income page.

        This method manages forward income pagination by:
        1. Implementing boundary validation through conditional logic
        2. Advancing page counter using arithmetic increment
        3. Updating display through specialised method calls

        The method utilises comparison operations and state management
        to ensure safe forward navigation within available income data.
        """
        # Navigation Validation: Ensure next page exists
        if self.current_page_income < self.total_pages_income - 1:  # Boolean: Forward boundary check
            # Page Progression: Advance to next page using increment operation
            self.current_page_income += 1  # Arithmetic: Increment page counter

            # Display Synchronisation: Update income button content
            self.update_buttons_income()  # Method call: Refresh income display

    def previous_page_income(self):
        """
        Navigation method to navigate to the previous income page.

        This method controls backward income pagination by:
        1. Validating navigation boundaries through comparison logic
        2. Reducing page counter via arithmetic decrement
        3. Synchronising display content through method execution

        The method applies conditional validation and counter manipulation
        to provide secure backward navigation within income data limits.
        """
        # Backward Validation: Check if previous page is accessible
        if self.current_page_income > 0:  # Boolean: Backward navigation validation
            # Page Retreat: Move to previous page using decrement operation
            self.current_page_income -= 1  # Arithmetic: Decrease page counter

            # Content Update: Refresh income button display for current page
            self.update_buttons_income()  # Method execution: Update income button content

    def show_expense_details(self, i):
        """
        Method to display detailed expense record information in a popup window.

        This method handles the complete expense detail display process by:
        1. Calculating actual record index using mathematical operations
        2. Validating data availability through boundary checking
        3. Creating modal popup window with appropriate styling
        4. Displaying all expense fields using formatted labels
        5. Providing edit and delete functionality through button controls

        Parameters:
        - i (int): Button index from the current page display

        The method uses GUI window management, data retrieval, and widget creation
        to provide comprehensive expense record viewing and interaction capabilities.
        """
        # Index Calculation: Determine actual record position using arithmetic operations
        # Mathematical formula: current page multiplied by items per page plus button index
        record_id = self.current_page_expense * self.items_per_page + i  # Integer: Actual record index

        # Boundary Validation: Check if calculated index exists in data array
        if record_id >= len(self.user_expense):  # Boolean: Data availability check
            return  # Control flow: Exit method if no data exists

        # Data Retrieval: Access specific expense record using array indexing
        record = self.user_expense[record_id]  # Dictionary: Selected expense record

        # Popup Creation: Create new modal window for detail display
        popup = tk.Toplevel(self.root)  # Toplevel widget: Modal popup window
        popup.title("Expense Details")  # String: Window title configuration
        popup.geometry("900x400")  # String: Window size specification v2.0 changes - Description limitation of 50 characters allow the user to see all of the input they wish to add
        popup.resizable(False, False)  # Boolean: Disable window resizing
        popup.grab_set()  # Modal behaviour: Focus capture for popup

        # Theme Application: Apply conditional background styling
        if self.dark_mode:  # Boolean: Dark theme preference check
            popup.configure(bg="#000000")  # Dark mode background colour
        else:
            popup.configure(bg="#02066F")  # Light mode background colour

        # Receipt Display: Create label for receipt number information
        # Using dictionary.get() method for safe data access with default empty string
        self.receipt_number_disp = tk.Label(popup, text=f"Receipt #: {record.get('Receipt #', '')}", font=("Arial", 16))
        # Relative positioning: Centre horizontally at 12% vertical position
        self.receipt_number_disp.place(relx=0.5, rely=0.12, anchor="center")

        # Date Display: Create label for date of purchase information
        # String formatting: Combine label text with record data
        self.DOP_disp = tk.Label(popup, text=f"Date of Purchase: {record.get('DOP', '')}", font=("Arial", 16))
        # Layout positioning: Centre horizontally at 24% vertical position
        self.DOP_disp.place(relx=0.5, rely=0.24, anchor="center")

        # Personnel Display: Create label for personnel information
        # Safe data access: Using get() method to prevent KeyError exceptions
        self.Personnel_disp = tk.Label(popup, text=f"Personnel: {record.get('Personnel', '')}", font=("Arial", 16))
        # Widget placement: Centre alignment at 36% vertical position
        self.Personnel_disp.place(relx=0.5, rely=0.36, anchor="center")

        # Amount Display: Create label for expense amount with currency formatting
        # String interpolation: Format amount with dollar sign prefix
        self.Amount_disp = tk.Label(popup, text=f"Amount: ${record.get('Amount', '')}", font=("Arial", 16))
        # Positioning: Centre horizontally at 48% vertical position
        self.Amount_disp.place(relx=0.5, rely=0.48, anchor="center")

        # Description Display: Create label for expense description
        # Data formatting: Display description field with appropriate labelling
        self.Description_disp = tk.Label(popup, text=f"Description: {record.get('Description', '')}",
                                         font=("Arial", 16))
        # Layout: Centre positioning at 60% vertical position
        self.Description_disp.place(relx=0.5, rely=0.6, anchor="center")

        # Widget Registration: Add all labels to theme management system
        # Theme system: Register widgets for consistent styling application
        self.add_widget('bluebg', 'labels', self.receipt_number_disp)
        self.add_widget('bluebg', 'labels', self.DOP_disp)
        self.add_widget('bluebg', 'labels', self.Personnel_disp)
        self.add_widget('bluebg', 'labels', self.Amount_disp)
        self.add_widget('bluebg', 'labels', self.Description_disp)

        # Edit Button: Create button for record modification functionality
        # Lambda function: Anonymous function for command parameter with closure
        self.edit_expense_button = tk.Button(popup, image=self.edit_logo,
                                             command=lambda: self.edit_expense_record(record_id, popup),
                                             relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Button positioning: Left side at 80% vertical position
        self.edit_expense_button.place(relx=0.2, rely=0.8, anchor="center")

        # Delete Button: Create button for record removal functionality
        # Event binding: Lambda function with record ID and popup window parameters
        self.delete_expense_button = tk.Button(popup, image=self.delete_logo,
                                               command=lambda: self.delete_expense_record(record_id, popup),
                                               relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Layout: Right side positioning at 80% vertical position
        self.delete_expense_button.place(relx=0.8, rely=0.8, anchor="center")

        # Button Registration: Add action buttons to theme management
        # Theme consistency: Register buttons for unified styling
        self.add_widget('bluebg', 'buttons', self.edit_expense_button)
        self.add_widget('bluebg', 'buttons', self.delete_expense_button)

        # Theme Application: Apply current theme settings to all popup widgets
        self.apply_theme()  # Method call: Finalise visual styling

    def show_income_details(self, i):
        """
        Method to display detailed income record information in a popup.

        This method manages the complete income detail presentation by:
        1. Computing actual record index through mathematical calculations
        2. Performing data boundary validation for safe access
        3. Constructing modal popup window with theme-appropriate styling
        4. Creating formatted labels for all income record fields
        5. Implementing edit and delete controls through button widgets

        Parameters:
        - i (int): Button index from the current page layout

        The method employs window management, data access patterns, and GUI construction
        to deliver comprehensive income record examination and modification capabilities.
        """
        # Record Identification: Calculate actual data index using arithmetic operations
        # Index formula: current page number times items per page plus button position
        record_id = self.current_page_income * self.items_per_page + i  # Integer: Calculated record position

        # Data Validation: Verify record existence within income data boundaries
        if record_id >= len(self.user_income):  # Boolean: Boundary check for data safety
            return  # Early return: Exit method when no valid data exists

        # Record Access: Retrieve specific income record using calculated index
        record = self.user_income[record_id]  # Dictionary: Target income record data

        # Modal Window: Create popup window for income detail display
        popup = tk.Toplevel(self.root)  # Toplevel widget: Independent popup window
        popup.title("Income Details")  # String: Descriptive window title
        popup.geometry("900x400")  # String: Fixed window dimensions v2.0 changes - Description limitation of 50 characters allow the user to see all of the input they wish to add
        popup.resizable(False, False)  # Boolean tuple: Disable horizontal and vertical resizing
        popup.grab_set()  # Focus management: Make popup modal

        # Background Styling: Apply theme-based background colouring
        if self.dark_mode:  # Boolean: Theme preference evaluation
            popup.configure(bg="#000000")  # Hex colour: Dark theme background
        else:
            popup.configure(bg="#02066F")  # Hex colour: Light theme background

        # Date Label: Create display widget for date of payment information
        # String formatting: Combine descriptive text with record data using f-string
        self.DOP_display = tk.Label(popup, text=f"Date of Payment: {record.get('DOP', '')}", font=("Arial", 16))
        # Relative positioning: Centre horizontally at 15% from top
        self.DOP_display.place(relx=0.5, rely=0.15, anchor="center")

        # Personnel Label: Create display widget for personnel information
        # Safe data access: Use dictionary get() method with empty string default
        self.Personnel_display = tk.Label(popup, text=f"Personnel: {record.get('Personnel', '')}", font=("Arial", 16))
        # Layout positioning: Centre alignment at 30% vertical position
        self.Personnel_display.place(relx=0.5, rely=0.3, anchor="center")

        # Amount Label: Create display widget for income amount with currency symbol
        # Currency formatting: Prefix amount with dollar sign for financial display
        self.Amount_display = tk.Label(popup, text=f"Amount: ${record.get('Amount', '')}", font=("Arial", 16))
        # Widget placement: Centre horizontally at 45% vertical position
        self.Amount_display.place(relx=0.5, rely=0.45, anchor="center")

        # Description Label: Create display widget for income description
        # Text formatting: Display full description with appropriate label
        self.Description_display = tk.Label(popup, text=f"Description: {record.get('Description', '')}",
                                            font=("Arial", 16))
        # Positioning: Centre alignment at 60% from window top
        self.Description_display.place(relx=0.5, rely=0.6, anchor="center")

        # Theme Registration: Add all display labels to theme management system
        # Widget management: Register labels for consistent theme application
        self.add_widget('bluebg', 'labels', self.DOP_display)
        self.add_widget('bluebg', 'labels', self.Personnel_display)
        self.add_widget('bluebg', 'labels', self.Amount_display)
        self.add_widget('bluebg', 'labels', self.Description_display)

        # Edit Control: Create button widget for record modification functionality
        # Lambda expression: Anonymous function binding with record ID and popup parameters
        self.edit_income_button = tk.Button(popup, image=self.edit_logo,
                                            command=lambda: self.edit_income_record(record_id, popup),
                                            relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Button layout: Left positioning at 80% vertical location
        self.edit_income_button.place(relx=0.2, rely=0.8, anchor="center")

        # Delete Control: Create button widget for record removal functionality
        # Event handling: Lambda function with closure over record ID and popup window
        self.delete_income_button = tk.Button(popup, image=self.delete_logo,
                                              command=lambda: self.delete_income_record(record_id, popup),
                                              relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Layout positioning: Right side at 80% from window top
        self.delete_income_button.place(relx=0.8, rely=0.8, anchor="center")

        # Button Registration: Add action buttons to theme management system
        # Theme consistency: Ensure buttons follow current theme styling
        self.add_widget('bluebg', 'buttons', self.edit_income_button)
        self.add_widget('bluebg', 'buttons', self.delete_income_button)

        # Theme Finalisation: Apply complete theme styling to all popup elements
        self.apply_theme()  # Method invocation: Complete visual theme application

    def edit_expense_record(self, record_id, details_popup):
        """
        Method to create and manage expense record editing interface.

        This method handles the complete expense editing process by:
        1. Retrieving target record data using array indexing
        2. Creating modal popup window with theme-appropriate styling
        3. Generating dynamic input fields for all expense attributes
        4. Implementing comprehensive data validation for user inputs
        5. Providing save/cancel functionality through button controls

        Parameters:
        - record_id (int): Index of the expense record to edit
        - details_popup (tk.Toplevel): Parent details window to close after editing

        The method employs dynamic widget creation, input validation, and data persistence
        to provide secure and user-friendly expense record modification capabilities.
        """
        # Data Retrieval: Access specific expense record using array indexing
        record = self.user_expense[record_id]  # Dictionary: Target expense record data

        # Edit Window Creation: Create modal popup for editing interface
        edit_popup = tk.Toplevel(self.root)  # Toplevel widget: Independent edit window
        edit_popup.title("Edit Expense Record")  # String: Descriptive window title
        edit_popup.geometry("900x400")  # String: Fixed window dimensions v2.0 changes - Description limitation of 50 characters allow the user to see all of the input they wish to add
        edit_popup.resizable(False, False)  # Boolean tuple: Disable window resizing
        edit_popup.grab_set()  # Modal behaviour: Capture focus for editing

        # Theme Configuration: Apply conditional background styling and store colour reference
        if self.dark_mode:  # Boolean: Dark theme preference check
            edit_popup.configure(bg="#000000")  # Dark mode background colour
            bg_color = "#000000"  # String: Background colour variable for labels
        else:
            edit_popup.configure(bg="#02066F")  # Light mode background colour
            bg_color = "#02066F"  # String: Background colour variable for consistency

        # Field Definition: Define expense record fields for dynamic widget creation
        fields = ["Receipt #", "DOP", "Personnel", "Amount", "Description"]  # List: Field names array
        self.edit_entries = {}  # Dictionary: Storage for entry widget references

        # Dynamic Widget Creation: Iterate through fields to create labels and entry widgets
        for i, key in enumerate(fields):  # Tuple unpacking: Index and field key
            # Label Text: Use field key as display text
            label_text = key  # String: Field name for label display

            # Label Creation: Create descriptive label for each field
            self.lbl = tk.Label(edit_popup, text=label_text + ":", bg=bg_color, font=("Arial", 16))
            # Positioning: Right-aligned labels using calculated vertical spacing
            # Mathematical calculation: 30 pixels base plus index times 45 pixels spacing
            self.lbl.place(relx=0.13, y=30 + i * 45, anchor='e')
            # Widget Registration: Add label to theme management system
            self.add_widget('bluebg', 'labels', self.lbl)

            # Entry Widget: Create input field for data editing
            self.entry = tk.Entry(edit_popup, font=("Arial", 16), width = 63)# v2.0 Changes: added extra width to allow users to enter their description or any otehr values to their fullest
            # Data Population: Insert existing record data using safe dictionary access
            # Type conversion: Convert to string for display in entry widget
            self.entry.insert(0, str(record.get(key, "")))
            # Layout: Left-aligned entries adjacent to labels
            self.entry.place(relx=0.14, y=30 + i * 45, anchor='w')
            # Reference Storage: Store entry widget in dictionary for later access
            self.edit_entries[key] = self.entry

        # Nested Function: Define save functionality with comprehensive validation
        def save_edit():
            """
            Nested function to validate inputs and save expense record changes.

            This function performs extensive data validation including:
            - Receipt number format and length validation
            - Date format validation and range checking
            - Amount format validation with decimal place limits
            - Error handling with user-friendly message boxes
            """
            # Receipt Validation: Retrieve and validate receipt number input
            receipt = self.edit_entries["Receipt #"].get()  # String: Receipt number from entry
            try:
                # Receipt Format Check: Validate digit format and length constraints
                # Boolean logic: Check if all characters are digits AND length is within range
                if receipt != "":  # Boolean: Check if receipt field is empty # v1.8 changes: Make sure the receipt field is not empty before actually checking if it is valid
                    if not (receipt.isdigit() and 5 <= len(receipt) <= 12):
                        # Receipt Error: Display specific validation message for receipt format
                        messagebox.showerror(title="Error",
                                             message="Receipt number must be 5 to 12 digits long",
                                             parent=edit_popup)
                        return  # Early return: Exit method without saving if receipt invalid

            # Exception Handling: Catch validation errors and display user message
            except Exception:
                # User Feedback: Display error dialogue with specific validation message
                messagebox.showerror(title="Error", message="Receipt must be a number between 5 and 12 digits",
                                     parent=edit_popup)
                return  # Early return: Exit function without saving

            # Date Validation: Retrieve and validate date of purchase input
            DOP = self.edit_entries["DOP"].get()  # String: Date input from entry widget
            try:
                # Date Parsing: Convert string to datetime object for validation
                # Using strptime for strict date format validation (DD/MM/YYYY)
                entered_date = datetime.strptime(DOP, "%d/%m/%Y")  # Datetime object: Parsed date

                # Future Date Check: Ensure date is not in the future
                if entered_date > datetime.today():  # Boolean: Future date validation
                    raise ValueError("Date in future")  # Exception: Invalid future date
                # Historical Range Check: Ensure reasonable historical date
                elif entered_date.year < 1950:  # Integer comparison: Year boundary check
                    raise ValueError("Year too early")  # Exception: Date too historical

            # Date Exception Handling: Catch parsing and validation errors
            except Exception:
                # Error Message: Comprehensive date validation error message
                messagebox.showerror(title="Error",
                                     message="Date must be in DD/MM/YYYY format, not in the future and after 1950",
                                     parent=edit_popup)
                return  # Function exit: Prevent saving with invalid date

            # v1.4 Changes

            Personnel = self.edit_entries["Personnel"].get()  # String: Personnel name from entry
            try:
                if len(Personnel) > 30:  # Boolean: Personnel length validation
                    raise ValueError("Personnel too long")  # Exception: Exceeds maximum
            except Exception:  # Personnel Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Personnel must be less than 30 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Amount Validation: Retrieve and validate expense amount input
            Amount = self.edit_entries["Amount"].get()  # String: Amount input from entry
            try:
                if '+' in Amount:  # Check fo symbols #v1.7
                    raise ValueError("Symbols")  # Exception: No symbolsamount - #v1.7
                # Numeric Conversion: Parse string to float for numerical validation
                amount_value = float(Amount)  # Float: Numeric representation of expense amount

                if amount_value < 0:  # Numeric comparison: Negative amount validation - #v1.7
                    raise ValueError("Negative amount")  # Exception: Invalid negative amount - #v1.7
                if amount_value == 0:  # Numeric comparison: Zero amount validation #v1.7
                    raise ValueError("Zero amount")  # Exception: Invalid zero amount - #v1.7

                # Range Validation: Check maximum amount limit
                if amount_value >= 10000000:  # Numeric comparison: Upper limit check
                    raise ValueError("Amount too large")  # Exception: Amount exceeds limit

                # Decimal Places Validation: Check decimal formatting
                parts = Amount.split('.')  # List: Split amount by decimal point
                # Decimal Places Check: Ensure maximum 2 decimal places
                if len(parts) == 2 and len(parts[1]) > 2:  # Boolean logic: Decimal validation
                    raise ValueError("Too many decimal places")  # Exception: Excessive decimals
                # Format Validation: Ensure only one decimal point
                if len(parts) > 2:  # Integer comparison: Multiple decimal points check
                    raise ValueError("Invalid number format")  # Exception: Invalid format

            # Amount Exception Handling: Catch numeric conversion and validation errors
            except ValueError:
                # Comprehensive Error Message: Detail all amount validation requirements
                messagebox.showerror(title="Error",
                                     message="Amount must be a valid number less than 10,000,000 and up to 2 decimal places",
                                     parent=edit_popup)
                return  # Early exit: Prevent saving with invalid amount

            # v2.0 changes: Add in description character limitations
            Description = self.edit_entries["Description"].get()  # String: Description input from entry
            try:
                if len(Description) > 50:  # Boolean: Description length validation
                    raise ValueError("Description too long")  # Exception: Exceeds maximum
            except Exception:  # Description Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Description must be less than 50 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Data Update: Apply validated changes to record dictionary
            for key in fields:  # Iteration: Process each field for update
                # Record Modification: Update dictionary with validated input data
                record[key] = self.edit_entries[key].get()  # String: Updated field value

            # Data Persistence: Save updated expense data to file
            self.save_expense_data()  # Method call: Write changes to CSV file

            # Interface Update: Refresh expense button display with new data
            self.update_buttons_expense()  # Method call: Update UI with changes

            # Window Management: Close edit and details popups
            edit_popup.destroy()  # Widget destruction: Close edit window
            details_popup.destroy()  # Widget destruction: Close details window

            # Success Feedback: Notify user of successful update
            messagebox.showinfo("Saved", "Expense record updated!", parent=self.root)  # User notification

        # Save Button: Create button for confirming edit changes
        self.save_expense_edit_button = tk.Button(edit_popup, image=self.checked_logo, text="Save",
                                                  font=("Arial", 14), compound="top",
                                                  command=save_edit, relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Button positioning: Left side at bottom of form
        self.save_expense_edit_button.place(relx=0.25, y=310, anchor="center")
        # Widget registration: Add save button to theme system
        self.add_widget('bluebg', 'buttons', self.save_expense_edit_button)

        # Cancel Button: Create button for discarding changes
        self.cancel_expense_edit_button = tk.Button(edit_popup, image=self.cross_logo, text="Cancel",
                                                    font=("Arial", 14), compound="top",
                                                    command=edit_popup.destroy, relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Button positioning: Right side at bottom of form
        self.cancel_expense_edit_button.place(relx=0.75, y=310, anchor="center")
        # Widget registration: Add cancel button to theme system
        self.add_widget('bluebg', 'buttons', self.cancel_expense_edit_button)

        # Keyboard Binding: Enable Enter key for save functionality
        edit_popup.unbind('<Return>')  # Event unbinding: Clear existing Return bindings
        # Lambda binding: Anonymous function for Enter key save trigger
        edit_popup.bind('<Return>', lambda event: self.save_expense_edit_button.invoke())

        # Theme Application: Apply current theme to all edit popup widgets
        self.apply_theme()  # Method call: Finalise visual styling

    def edit_income_record(self, record_id, details_popup):
        """
        Method to create and manage income record editing interface.

        This method handles the complete income editing process by:
        1. Accessing target record data through array indexing
        2. Constructing modal popup window with consistent styling
        3. Creating dynamic input fields for all income attributes
        4. Implementing robust data validation for user inputs
        5. Providing save/cancel controls through button widgets

        Parameters:
        - record_id (int): Index of the income record to edit
        - details_popup (tk.Toplevel): Parent details window to close after editing

        The method utilises dynamic form generation, input validation, and data management
        to deliver secure and intuitive income record modification functionality.
        """
        # Record Access: Retrieve specific income record using array indexing
        record = self.user_income[record_id]  # Dictionary: Target income record data

        # Edit Interface: Create modal popup window for income editing
        edit_popup = tk.Toplevel(self.root)  # Toplevel widget: Independent edit window
        edit_popup.title("Edit Income Record")  # String: Window title configuration
        edit_popup.geometry("900x400")  # String: Fixed window size specification v2.0 changes - Description limitation of 50 characters allow the user to see all of the input they wish to add
        edit_popup.resizable(False, False)  # Boolean tuple: Disable window resizing
        edit_popup.grab_set()  # Modal focus: Capture user attention

        # Theme Setup: Configure background colour based on user preference
        if self.dark_mode:  # Boolean: Dark theme preference evaluation
            edit_popup.configure(bg="#000000")  # Hex colour: Dark background
            bg_color = "#000000"  # String: Colour variable for label styling
        else:
            edit_popup.configure(bg="#02066F")  # Hex colour: Light background
            bg_color = "#02066F"  # String: Consistent colour reference

        # Field Configuration: Define income record fields for form generation
        fields = ["DOP", "Personnel", "Amount", "Description"]  # List: Income field names
        self.edited_entries = {}  # Dictionary: Entry widget storage container

        # Form Generation: Create labels and entry widgets dynamically
        for i, key in enumerate(fields):  # Enumeration: Index and field name iteration
            # Label Configuration: Use field key for display text
            label_text = key  # String: Field identifier for user display

            # Label Widget: Create descriptive label for each input field
            self.lbl = tk.Label(edit_popup, text=label_text + ":", bg=bg_color, font=("Arial", 16))
            # Label positioning: Right-aligned with calculated vertical spacing
            # Arithmetic calculation: Base position plus index-based offset
            self.lbl.place(relx=0.13, y=30 + i * 55, anchor='e')
            # Theme registration: Add label to styling system
            self.add_widget('bluebg', 'labels', self.lbl)

            # Entry Field: Create input widget for data modification
            self.entry = tk.Entry(edit_popup, font=("Arial", 16), width = 63) # v2.0 Changes: added extra width to allow users to enter their description or any otehr values to their fullest
            # Data pre-population: Insert existing record data for editing
            # Type conversion: Ensure string format for entry widget compatibility
            self.entry.insert(0, str(record.get(key, "")))
            # Entry positioning: Left-aligned adjacent to corresponding label
            self.entry.place(relx=0.14, y=30 + i * 55, anchor='w')
            # Widget storage: Store entry reference for validation and saving
            self.edited_entries[key] = self.entry

        # Validation Function: Define save functionality with input validation
        def save_edit():
            """
            Nested function to validate inputs and persist income record changes.

            This function implements comprehensive validation including:
            - Date formatting and range validation
            - Amount format validation with precision limits
            - Error handling with informative user messages
            """
            # Date Input Validation: Retrieve and validate date of payment
            DOP = self.edited_entries["DOP"].get()  # String: Date input from entry widget
            try:
                # Date Format Parsing: Convert string to datetime for validation
                # Strict format requirement: DD/MM/YYYY pattern enforcement
                entered_date = datetime.strptime(DOP, "%d/%m/%Y")  # Datetime: Parsed date object

                # Future Date Validation: Prevent future date entries
                if entered_date > datetime.today():  # Boolean: Future date check
                    raise ValueError("Date in future")  # Exception: Invalid future date
                # Historical Boundary: Ensure reasonable date range
                elif entered_date.year < 1950:  # Integer: Year boundary validation
                    raise ValueError("Year too early")  # Exception: Date too historical

            # Date Error Handling: Manage parsing and validation exceptions
            except Exception:
                # User Error Message: Comprehensive date validation requirements
                messagebox.showerror(title="Error",
                                     message="Date must be in DD/MM/YYYY format, not in the future and after 1950",
                                     parent=edit_popup)
                return  # Function termination: Prevent saving with invalid date

            # v1.4 Changes

            Personnel = self.edited_entries["Personnel"].get()  # String: Personnel name from entry
            try:
                if len(Personnel) > 30:  # Boolean: Personnel length validation
                    raise ValueError("Personnel too long")  # Exception: Exceeds maximum
            except Exception:  # Personnel Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Personnel must be less than 30 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Amount Input Validation: Retrieve and validate income amount
            Amount = self.edited_entries["Amount"].get()  # String: Amount from entry field
            try:
                if '+' in Amount:  # Check fo symbols #v1.7
                    raise ValueError("Symbols")  # Exception: No symbolsamount - #v1.7
                # Numeric Conversion: Parse string to float for numerical validation
                amount_value = float(Amount)  # Float: Numeric representation of expense amount

                if amount_value < 0:  # Numeric comparison: Negative amount validation - #v1.7
                    raise ValueError("Negative amount")  # Exception: Invalid negative amount - #v1.7
                if amount_value == 0:  # Numeric comparison: Zero amount validation #v1.7
                    raise ValueError("Zero amount")  # Exception: Invalid zero amount - #v1.7

                # Maximum Value Check: Enforce upper limit constraint
                if amount_value >= 10000000:  # Numeric comparison: Limit validation
                    raise ValueError("Amount too large")  # Exception: Exceeds maximum

                # Decimal Precision Validation: Check decimal place formatting
                parts = Amount.split('.')  # List: Amount components split by decimal
                # Precision Check: Ensure maximum two decimal places
                if len(parts) == 2 and len(parts[1]) > 2:  # Boolean: Decimal places validation
                    raise ValueError("Too many decimal places")  # Exception: Excessive precision
                # Format Integrity: Ensure single decimal point
                if len(parts) > 2:  # Integer: Multiple decimal points check
                    raise ValueError("Invalid number format")  # Exception: Format error

            # Amount Error Handling: Manage numeric validation exceptions
            except ValueError:
                # Detailed Error Message: Comprehensive amount requirements
                messagebox.showerror(title="Error",
                                     message="Amount must be a valid number less than 10,000,000 and up to 2 decimal places",
                                     parent=edit_popup)
                return  # Early return: Prevent saving with invalid amount

            # v2.0 changes: Add in description character limitations
            Description = self.edited_entries["Description"].get()  # String: Description from entry field
            try:
                if len(Description) > 50:  # Boolean: Description length validation
                    raise ValueError("Description too long")  # Exception: Exceeds maximum
            except Exception:  # Description Error Handling: Catch validation errors and display user message
                messagebox.showerror(title="Error",
                                     message="Description must be less than 50 characters",
                                     parent=edit_popup)  # User feedback: Display error dialogue
                return  # Early return: Exit function without saving

            # Record Update: Apply validated changes to income record
            for key in fields:  # Field iteration: Process each input field
                # Data modification: Update record dictionary with validated input
                record[key] = self.edited_entries[key].get()  # String: Updated field value

            # Data Persistence: Save modified income data to storage
            self.save_income_data()  # Method call: Write changes to CSV file

            # UI Synchronisation: Update income button display
            self.update_buttons_income()  # Method call: Refresh interface with changes

            # Window Cleanup: Close editing and details windows
            edit_popup.destroy()  # Widget destruction: Remove edit window
            details_popup.destroy()  # Widget destruction: Remove details window

            # Success Notification: Inform user of successful update
            messagebox.showinfo("Saved", "Income record updated!", parent=self.root)  # User feedback

        # Save Control: Create save button with validation command
        self.save_income_edit_button = tk.Button(edit_popup, image=self.checked_logo, text="Save",
                                                 font=("Arial", 14), compound="top",
                                                 command=save_edit, relief="flat", cursor="hand2")#v1.9 changes added in cursor change
        # Save positioning: Left side of button area
        self.save_income_edit_button.place(relx=0.25, y=310, anchor="center")
        # Theme integration: Register save button for styling
        self.add_widget('bluebg', 'buttons', self.save_income_edit_button)

        # Cancel Control: Create cancel button for discarding changes
        self.cancel_income_edit_button = tk.Button(edit_popup, image=self.cross_logo, text="Cancel",
                                                   font=("Arial", 14), compound="top",
                                                   command=edit_popup.destroy, relief="flat", cursor="hand2") #v1.9 changes added in cursor change
        # Cancel positioning: Right side of button area
        self.cancel_income_edit_button.place(relx=0.75, y=310, anchor="center")
        # Theme integration: Register cancel button for styling
        self.add_widget('bluebg', 'buttons', self.cancel_income_edit_button)

        # Keyboard Shortcut: Configure Enter key for save functionality
        edit_popup.unbind('<Return>')  # Event cleanup: Remove existing Return bindings
        # Event binding: Lambda expression for Enter key save trigger
        edit_popup.bind('<Return>', lambda event: self.save_income_edit_button.invoke())

        # Visual finalisation: Apply theme styling to all popup elements
        self.apply_theme()  # Method call: Complete theme application

    def delete_expense_record(self, record_id, details_popup):
        """
        Method to handle expense record deletion with user confirmation.

        This method manages the expense deletion process by:
        1. Displaying confirmation dialogue for user verification
        2. Removing record from data array if confirmed
        3. Persisting changes to storage system
        4. Updating user interface to reflect deletion
        5. Closing details popup after successful deletion

        Parameters:
        - record_id (int): Index of expense record to delete
        - details_popup (tk.Toplevel): Details window to close after deletion

        The method employs user confirmation, data manipulation, and interface updates
        to provide safe and responsive expense record removal functionality.
        """
        # User Confirmation: Display yes/no dialogue for deletion verification
        # Boolean return: True if user confirms, False if cancelled
        delete_record = messagebox.askyesno(title='Delete Record',
                                            message='Are you sure you want to delete this record?',
                                            parent=details_popup)

        # Confirmation Processing: Execute deletion if user confirms
        if delete_record:  # Boolean: User confirmation check
            # Data Removal: Delete expense record from array using index
            del self.user_expense[record_id]  # Array operation: Remove record at specified index

            # Data Persistence: Save updated expense data without deleted record
            self.save_expense_data()  # Method call: Write changes to CSV file

            # Interface Update: Refresh expense button display
            self.update_buttons_expense()  # Method call: Update UI after deletion

            # Window Management: Close details popup after successful deletion
            details_popup.destroy()  # Widget destruction: Remove details window
        else:
            # Cancellation Handling: Exit function if user cancels deletion
            return  # Early return: No action taken when deletion cancelled

    def delete_income_record(self, record_id, details_popup):
        """
        Method to handle income record deletion with user confirmation.

        This method manages the income deletion process by:
        1. Presenting confirmation dialogue for user verification
        2. Removing record from income data array if confirmed
        3. Saving changes to persistent storage
        4. Refreshing user interface elements
        5. Providing success feedback and closing windows

        Parameters:
        - record_id (int): Index of income record to delete
        - details_popup (tk.Toplevel): Details window to close after deletion

        The method utilises confirmation dialogues, array manipulation, and UI updates
        to deliver secure and user-friendly income record deletion capabilities.
        """
        # Deletion Confirmation: Present user with confirmation dialogue
        # Boolean response: Captures user's deletion decision
        delete_record = messagebox.askyesno(title='Delete Record',
                                            message='Are you sure you want to delete this record?',
                                            parent=details_popup)

        # Confirmation Logic: Process deletion based on user response
        if delete_record:  # Boolean: Confirmed deletion check
            # Record Removal: Delete income record from data array
            del self.user_income[record_id]  # Array modification: Remove specified record

            # Data Persistence: Save modified income data to file
            self.save_income_data()  # Method call: Write updated data to CSV

            # Interface Refresh: Update income button display after deletion
            self.update_buttons_income()  # Method call: Synchronise UI with data changes

            # Window Cleanup: Close details popup after successful deletion
            details_popup.destroy()  # Widget destruction: Remove details window

            # Success Feedback: Notify user of successful deletion
            messagebox.showinfo("Deleted", "Income record deleted!", parent=details_popup)  # User notification
        else:
            # Cancellation Response: Handle user cancellation gracefully
            return  # Function exit: No operations performed when cancelled

    def settings_page(self):
        """
        Method to create and show the settings page.

        This method does these things:
        1. Sets the current page name for tracking
        2. Clears the old screen content
        3. Makes the sidebar menu
        4. Creates the settings page layout
        5. Adds dark mode controls

        The method uses GUI widgets and layout positioning
        to make a user-friendly settings interface.
        """
        # Page Tracking: Set current page name using string assignment
        self.current_page_name = 'settings'  # String: Page name for navigation

        # Screen Management: Clear old page content
        self.clear_screen()  # Method call: Remove previous widgets

        # Navigation: Create sidebar menu
        self.sidebar_generation()  # Method call: Build navigation menu

        # Main Container: Create frame for settings content
        self.settings_frame = tk.Frame(self.root, bg='#02066F', width=1788, height=1080)
        # Positioning: Place frame next to sidebar
        self.settings_frame.place(x=132, y=0, anchor='nw')
        # Widget Registration: Add frame to theme system
        self.add_widget('bluebg', 'frames', self.settings_frame)

        # Page Title: Create main heading label
        self.settings_heading = tk.Label(self.settings_frame, text='Settings',
                                         font=('Arial', 50), fg='white', bg='#02066F')
        # Layout: Centre the heading at top of page
        self.settings_heading.place(relx=0.5, y=50, anchor='center')
        # Theme Management: Register heading for colour changes
        self.add_widget('bluebg', 'labels', self.settings_heading)

        # Dark Mode Label: Create text label for dark mode option
        self.dark_mode_label = tk.Label(self.settings_frame, text='Dark Mode',
                                        font=('Arial', 20), fg='white', bg='#02066F')
        # Positioning: Centre the label below heading
        self.dark_mode_label.place(relx=0.5, y=150, anchor='center')
        # Widget Registration: Add label to theme system
        self.add_widget('bluebg', 'labels', self.dark_mode_label)

        # Boolean Variable: Create variable to track checkbox state
        # Using current dark mode setting as starting value
        self.dark_mode_var = tk.BooleanVar(value=self.dark_mode)

        # Checkbox Control: Create checkbox for enabling dark theme
        self.dark_mode_check = tk.Checkbutton(
            self.settings_frame,
            text="Enable dark theme",  # String: Checkbox label text
            variable=self.dark_mode_var,  # Boolean variable: Tracks checked state
            command=self.toggle_dark_mode,  # Method: Called when checkbox clicked
            font=('Arial', 10),  # Font: Text styling
            cursor='hand2'
        )
        # Layout: Position checkbox at centre of page
        self.dark_mode_check.place(relx=0.5, y=150, anchor='center')
        # Theme System: Register checkbox for colour updates
        self.add_widget('bluebg', 'checkbuttons', self.dark_mode_check)
        self.root.unbind('<Escape>')  # v1.6 change: Unbind escape key
        self.root.bind('<Escape>', lambda event: self.main_window())  # v1.6 change: Bind escape key to log_out function

        # Theme Application: Apply current theme colours to all widgets
        self.apply_theme()  # Method call: Update visual appearance

    def toggle_dark_mode(self):
        """
        Method to switch between light and dark themes.

        This method handles theme switching by:
        1. Getting the checkbox value
        2. Updating the dark mode setting
        3. Applying the new theme colours
        4. Saving the setting to file

        The method uses boolean variables and file operations
        to manage user theme preferences.
        """
        # State Update: Get checkbox value and update dark mode setting
        self.dark_mode = self.dark_mode_var.get()  # Boolean: Get checkbox state

        # Visual Update: Apply new theme colours immediately
        self.apply_theme()  # Method call: Change widget colours

        # Persistence: Save new setting to file
        self.save_settings()  # Method call: Write setting to disk

    def add_widget(self, category, widget_type, widget):
        """
        Method to register widgets for theme management.

        This method adds widgets to the theme system by:
        1. Checking if category and type exist
        2. Adding widget to the correct list

        Parameters:
        - category (str): Theme category like 'bluebg' or 'whitebg'
        - widget_type (str): Widget type like 'labels' or 'buttons'
        - widget: The actual widget object to register

        The method uses nested dictionaries and lists
        to organise widgets for theme application.
        """
        # Widget Registration: Add widget to theme management system
        # Conditional Check: Make sure category and type exist in dictionary
        if category in self.widgets and widget_type in self.widgets[category]:
            # List Addition: Add widget to appropriate list for theme updates
            self.widgets[category][widget_type].append(widget)

    def save_settings(self):
        """
        Method to save user settings to a text file.

        This method saves settings by:
        1. Opening settings file in write mode
        2. Writing dark mode setting as text

        The method uses file I/O operations and string formatting
        to store user preferences permanently.
        """
        # File Writing: Save settings to text file
        with open('settings.txt', 'w') as f:  # File object: Open for writing
            # Data Writing: Write dark mode setting using formatted string
            f.write(f"dark_mode={self.dark_mode}\n")  # String: Setting value

    def load_settings(self):
        """
        Method to load user settings from file.

        This method loads settings by:
        1. Checking if settings file exists
        2. Reading file content
        3. Looking for dark mode setting
        4. Returning true or false for dark mode

        The method uses file operations and string searching
        to restore user preferences.
        """
        try:
            # File Existence Check: See if settings file exists
            if os.path.exists('settings.txt'):  # Boolean: File existence check
                # File Reading: Open and read settings file
                with open('settings.txt', 'r') as f:  # File object: Open for reading
                    # Content Reading: Get all text from file
                    content = f.read()  # String: File contents
                    # Setting Search: Look for dark mode setting in content
                    if 'dark_mode=True' in content:  # Boolean: String contains check
                        return True  # Return: Dark mode is enabled
        # Error Handling: Catch file reading problems
        except Exception as e:
            # Error Output: Print error message for debugging
            print(f"Error loading settings: {e}")  # String formatting: Error message

        # Default Return: Return false if no setting found or error occurred
        return False  # Boolean: Default to light mode

    def apply_theme(self):
        """
        Method to apply theme colours to all registered widgets.

        This method applies themes by:
        1. Choosing theme based on dark mode setting
        2. Updating root window colour
        3. Going through all widget categories
        4. Applying colours to each widget type
        5. Handling destroyed widgets safely

        The method uses nested loops and exception handling
        to update widget appearance reliably.
        """
        # Theme Selection: Choose theme dictionary based on current mode
        # Conditional Expression: Pick 'dark' or 'light' theme
        theme_mode = 'dark' if self.dark_mode else 'light'  # String: Theme name

        # Root Window: Apply background colour to main window
        try:
            # Window Configuration: Set main window background colour
            self.root.configure(bg=self.themes[theme_mode]['bluebg']['bg'])
        # Error Handling: Catch window destruction errors
        except tk.TclError:
            return  # Early Return: Exit if window was destroyed

        # Widget Processing: Go through all widget categories
        for category in self.widgets:  # String: Category name like 'bluebg'
            # Theme Data: Get colour scheme for current category
            theme = self.themes[theme_mode][category]  # Dictionary: Colour settings

            # Frame Updates: Apply colours to all frame widgets
            for frame in self.widgets[category]['frames']:  # Widget: Frame object
                try:
                    # Frame Configuration: Set background colour
                    frame.configure(bg=theme['bg'])  # Colour: Background setting
                # Exception Handling: Skip destroyed widgets
                except tk.TclError:
                    continue  # Loop Control: Skip to next widget

            # Label Updates: Apply colours to all label widgets
            for label in self.widgets[category]['labels']:  # Widget: Label object
                try:
                    # Label Configuration: Set background and text colours
                    label.configure(bg=theme['bg'], fg=theme['fg'])
                # Error Handling: Handle destroyed widgets
                except tk.TclError:
                    continue  # Control Flow: Continue to next label

            # Button Updates: Apply colours to all button widgets
            for button in self.widgets[category]['buttons']:  # Widget: Button object
                try:
                    # Button Configuration: Set background and text colours
                    button.configure(bg=theme['bg'], fg=theme['fg'])
                # Exception Management: Skip destroyed buttons
                except tk.TclError:
                    continue  # Loop Continuation: Process next button

            # Checkbox Updates: Apply colours to all checkbox widgets
            for checkbutton in self.widgets[category]['checkbuttons']:  # Widget: Checkbutton object
                try:
                    # Checkbox Configuration: Set background and text colours
                    checkbutton.configure(bg=theme['bg'], fg=theme['fg'])
                # Error Handling: Handle widget destruction
                except tk.TclError:
                    continue  # Continue Processing: Move to next checkbox

            # Canvas Updates: Apply colours to all canvas widgets
            for canvas in self.widgets[category]['canvases']:  # Widget: Canvas object
                try:
                    # Canvas Configuration: Set background colour
                    canvas.configure(bg=theme['bg'])
                # Exception Handling: Skip destroyed canvases
                except tk.TclError:
                    continue  # Loop Control: Continue processing

            # Entry Updates: Apply colours to all entry widgets
            for entry in self.widgets[category]['entries']:  # Widget: Entry object
                try:
                    # Entry Configuration: Set colours and border style
                    entry.configure(bg=theme['bg'], fg=theme['fg'], relief='solid',
                                    highlightthickness=1.5, highlightcolor=theme['fg'])
                    # Cursor Colour: Set text cursor colour based on theme
                    if self.dark_mode:  # Boolean: Dark mode check
                        entry.configure(insertbackground='white')  # White cursor for dark theme
                    else:
                        entry.configure(insertbackground='black')  # Black cursor for light theme
                # Error Management: Handle destroyed entries
                except tk.TclError:
                    continue  # Continue Loop: Process next entry

            # Separator Updates: Apply colours to all separator widgets
            for seperator in self.widgets[category]['seperators']:  # Widget: Separator object
                try:
                    # Separator Configuration: Set background colour
                    seperator.configure(bg=theme['bg'])
                # Exception Handling: Skip destroyed separators
                except tk.TclError:
                    continue  # Loop Continuation: Next separator

            # Popup Updates: Apply colours to all popup windows
            for toplevel in self.widgets[category]['toplevels']:  # Widget: Toplevel window
                try:
                    # Window Configuration: Set background and text colours
                    toplevel.configure(bg=theme['bg'], fg=theme['fg'])
                # Error Handling: Handle destroyed popups
                except tk.TclError:
                    continue  # Continue Processing: Next popup

    def log_out(self):
        """
        Method to handle user logout with confirmation.

        This method manages logout by:
        1. Showing confirmation message box
        2. Going to login window if confirmed
        3. Staying on current page if cancelled

        The method uses message boxes and conditional logic
        to provide safe logout functionality.
        """
        # User Confirmation: Show yes/no dialogue for logout
        # Boolean Return: True if user clicks yes, False if no
        log_out_question = messagebox.askyesno(title="Confirm",
                                               message="Are you sure you would like to log out?", parent=self.root)

        # Confirmation Processing: Handle user response
        if log_out_question:  # Boolean: User confirmed logout
            # Navigation: Go to login window
            self.login_window()  # Method call: Show login screen
        else:
            # Cancellation: Do nothing if user cancelled
            return  # Early Return: Stay on current page

    def add_disappearing_text(self, entry, text):
        """
        Method to add placeholder text that disappears when clicked.

        This method creates placeholder text by:
        1. Adding initial text to entry widget
        2. Setting text colour
        3. Creating focus event handlers
        4. Binding events to entry widget

        Parameters:
        - entry: The entry widget to add placeholder to
        - text (str): The placeholder text to show

        The method uses event binding and nested functions
        to create interactive placeholder behaviour.
        """
        # Initial Setup: Add placeholder text to entry
        entry.insert(0, text)  # Insert: Add text at start of entry
        entry.config(fg="white")  # Colour: Set text to white

        # Focus In Handler: Define what happens when entry is clicked
        def on_focus_in(event):
            """Clear placeholder text when entry gains focus."""
            # Text Check: See if entry still has placeholder text
            if entry.get() == text:  # String comparison: Check for placeholder
                # Text Clearing: Remove all text from entry
                entry.delete(0, "end")  # Delete: Remove from start to end
                # Colour Update: Set text colour to white
                entry.config(fg="white")

        # Focus Out Handler: Define what happens when entry loses focus
        def on_focus_out(event):
            """Restore placeholder text if entry is empty."""
            # Empty Check: See if entry has no text
            if entry.get() == "":  # String comparison: Check for empty entry
                # Text Restoration: Put placeholder text back
                entry.insert(0, text)  # Insert: Add placeholder at start
                # Colour Update: Set text colour to white
                entry.config(fg="white")

        def on_focus_out(event):
            """Duplicate function - should be removed."""
            # Empty Check: Check if entry is empty
            if entry.get() == '':  # String comparison: Empty string check
                # Text Addition: Add placeholder text back
                entry.insert(0, text)  # Insert: Place text at beginning
                # Colour Setting: Set text to white
                entry.config(fg="white")

        # Event Binding: Connect focus events to handler functions
        entry.bind("<FocusIn>", on_focus_in)  # Event: When entry gets focus
        entry.bind("<FocusOut>", on_focus_out)  # Event: When entry loses focus

    def refresh_page(self):
        """
        Method to reload the current page.

        This method refreshes pages by:
        1. Checking current page name
        2. Calling appropriate page method

        The method uses conditional logic and method calls
        to redraw the current page interface.
        """
        # Page Routing: Check current page and call appropriate method
        if self.current_page_name == 'home':  # String comparison: Home page check
            # Home Page: Reload main window
            self.main_window()  # Method call: Show home page

        elif self.current_page_name == 'logbook':  # String comparison: Logbook check
            # Logbook Page: Reload logbook interface
            self.logbook()  # Method call: Show logbook page

        elif self.current_page_name == 'settings':  # String comparison: Settings check
            # Settings Page: Reload settings interface
            self.settings_page()  # Method call: Show settings page

        elif self.current_page_name == 'home_income':  # String comparison: Income page check
            # Income Page: Reload income interface
            self.home_income()  # Method call: Show income page

        elif self.current_page_name == 'home_expense':  # String comparison: Expense page check
            # Expense Page: Reload expense interface
            self.home_expense()  # Method call: Show expense page

    def save_expense_data(self):
        """
        Method to save all expense data to CSV file.

        This method saves expenses by:
        1. Creating filename with username
        2. Opening CSV file for writing
        3. Writing header row
        4. Writing all expense records

        The method uses file I/O and CSV operations
        to store expense data permanently.
        """
        # Filename Creation: Build user-specific filename
        filename = self.username + "_expense.csv"  # String: User's expense file

        # File Writing: Open CSV file and write data
        with open(filename, "w", newline="") as f:  # File object: CSV file for writing
            # CSV Writer: Create writer object for structured data
            writer = csv.writer(f)  # CSV writer: Handles comma separation

            # Header Row: Write column names
            writer.writerow(["Receipt #", "DOP", "Personnel", "Amount", "Description"])

            # Data Writing: Go through all expense records
            for record in self.user_expense:  # Dictionary: Individual expense record
                # Row Writing: Write each field using safe dictionary access
                writer.writerow([
                    record.get("Receipt #", ""),  # String: Receipt number or empty
                    record.get("DOP", ""),  # String: Date or empty
                    record.get("Personnel", ""),  # String: Personnel or empty
                    record.get("Amount", ""),  # String: Amount or empty
                    record.get("Description", "")  # String: Description or empty
                ])

    def save_income_data(self):
        """
        Method to save all income data to CSV file.

        This method saves income by:
        1. Building filename using username
        2. Opening CSV file for writing
        3. Writing column headers
        4. Writing all income records

        The method uses file operations and CSV formatting
        to store income data permanently.
        """
        # Filename Building: Create user-specific income filename
        filename = self.username + "_income.csv"  # String: User's income file

        # File Operations: Open CSV file and write data
        with open(filename, "w", newline="") as f:  # File object: CSV file for writing
            # CSV Writer: Create writer for comma-separated values
            writer = csv.writer(f)  # CSV writer: Handles data formatting

            # Header Writing: Write column names
            writer.writerow(["DOP", "Personnel", "Amount", "Description"])

            # Record Writing: Process each income record
            for record in self.user_income:  # Dictionary: Individual income record
                # Data Writing: Write fields using safe dictionary access
                writer.writerow([
                    record.get("DOP", ""),  # String: Date or empty
                    record.get("Personnel", ""),  # String: Personnel or empty
                    record.get("Amount", ""),  # String: Amount or empty
                    record.get("Description", "")  # String: Description or empty
                ])

    def run(self):
        """
        Method to start the application main loop.

        This method starts the application by:
        1. Calling tkinter's main event loop

        The method uses tkinter's mainloop function
        to keep the application running and responsive.
        """
        # Application Loop: Start main tkinter event loop
        self.root.mainloop()  # Method call: Keep application running

    # Application Entry Point: Check if file is run directly


if __name__ == "__main__":  # String comparison: Check if main module
    # Application Creation: Create new app instance
    app = ReceiptrixApp()  # Object: Main application instance
    # Application Start: Run the application
    app.run()  # Method call: Start main loop