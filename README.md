# GroceryMate Test Automation (PyCharm-ready)

Project created for Test Automation final project.  
Automates test cases for: https://grocerymate.masterschool.com

## Requirements
- Python 3.8+ (3.10 recommended)
- PyCharm (open the project folder)
- Install packages: `pip install -r requirements.txt`
- Run tests and generate HTML report:
```bash
pytest --html=reports/report.html
```

## Structure
```
grocerymate_selenium_pytest_project/
├── pages/          # Page Object Model classes
├── tests/          # pytest test files
├── utils/          # constants and helpers
├── reports/        # test reports will be saved here
├── screenshots/    # failure screenshots
├── requirements.txt
├── pytest.ini
├── conftest.py
└── README.md
```

## Notes
- Uses `webdriver-manager` to automatically manage ChromeDriver.
- Update `utils/constants.py` with valid credentials before running parameterized login tests.
- PyCharm: open this folder as a project. Configure an interpreter (virtualenv) and run tests via pytest run configuration.

