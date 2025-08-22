### Step-by-Step Guide

1. **Check Python Version**
   - Open Terminal and run:
     ```bash
     python3 --version
     ```
   - Ensure Python 3.6 or higher is installed (Django 4.x requires Python 3.6+). If not, install it using Homebrew:
     ```bash
     brew install python3
     ```

2. **Set Up a Virtual Environment**
   - Virtual environments isolate project dependencies. Create one:
     ```bash
     python3 -m venv myenv
     ```
   - Activate it:
     ```bash
     source myenv/bin/activate
     ```
   - Your Terminal prompt should change, indicating the virtual environment is active.

3. **Install Django**
   - With the virtual environment active, install Django using pip:
     ```bash
     pip install django
     ```
   - Verify the installation:
     ```bash
     django-admin --version
     ```
   - This should display the installed Django version (e.g., 4.2.7).

4. **Create a Django Project (Optional Test)**
   - To confirm Django is working, create a sample project:
     ```bash
     django-admin startproject myproject
     cd myproject
     python3 manage.py runserver

     python3 manage.py startapp myproject
     ```
   - Open a browser and go to `http://127.0.0.1:8000`. You should see Django’s welcome page.

5. **Deactivate the Virtual Environment**
   - When done, exit the virtual environment:
     ```bash
     deactivate
     ```

### Additional Notes
- **Python Installation**: If you don’t have Homebrew, download Python from [python.org](https://www.python.org/downloads/) or use `pyenv` for managing multiple Python versions:
  ```bash
  brew install pyenv
  pyenv install 3.11.6
  pyenv global 3.11.6
  ```
- **Pip Upgrade**: Ensure pip is up-to-date:
  ```bash
  pip install --upgrade pip
  ```


