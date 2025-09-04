# Receiptrix Desktop App

## Setup

1. **Requirements**
   - Python 3.7+
   - [Pillow](https://python-pillow.org/) library (`pip install pillow`)
   - All required PNG images in the `assets/` folder (see below).

2. **Image Assets**
   - Place these files in an `assets/` directory next to your script:
     - HomePage.png
     - SearchLogo.png
     - AddLogo.png
     - LogbookLogo.png
     - SettingsLogo.png
     - LogoutLogo.png
     - income_logo.png
     - expense_logo.png
     - ReceiptrixLogo.png
     - Go_left.png
     - Next_Logo.png
     - edit.png
     - trash.png
     - checked.png
     - cross.png

3. **Run the App**
   ```sh
   python Receiptrix.py
   ```

4. **First Use**
   - Create a user account on the login screen.
   - Data is saved in CSV files per user (in the same folder).

## Features

- Login/Logout
- User registration
- Add/view/search/update/delete income and expense records
- Dark mode and light mode
- CSV-based data storage
- All GUI, no command line needed

## Notes

- All files are stored locally. No cloud or database required.
- You can safely move or backup your CSV files for your own records.
