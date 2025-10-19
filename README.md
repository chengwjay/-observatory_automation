# MyObservatory Automation

This project provides automated testing for the Hong Kong Observatory (HKO) MyObservatory mobile application, focusing on the 9-day weather forecast functionality. The automation includes both API testing and UI testing using Appium.

## Project Structure

```
MyObservatory_Automation/
├── apk/                                    # Android APK files
│   ├── myobservatory-5-16.apk             # Main application APK
│   └── myobservatory-5-16.apk.idsig       # APK signature file
├── features/                              # BDD feature files
│   └── nine_days_forecast.feature         # Gherkin feature definition
├── tests/                                 # Test files
│   ├── test_nine_days_forecast_api.py     # API tests for weather data
│   └── test_nine_days_forecast_ui.py      # UI tests using Appium
├── utils/                                 # Utility modules
│   ├── driverr_actions.py                 # Appium driver helper functions
│   └── utils.py                           # General utility functions
├── record_videos/                          # Test execution recordings
│   └── App_Screen_recording.webm          # Screen recording of test execution
├── conftest.py                            # Pytest configuration and fixtures
└── README                                 # This documentation file
```

## Folder Descriptions

### `/apk/`
Contains the Android application package files:
- `myobservatory-5-16.apk`: The main HKO MyObservatory app APK file
- `myobservatory-5-16.apk.idsig`: Digital signature file for the APK

### `/features/`
Contains BDD (Behavior Driven Development) feature files written in Gherkin syntax:
- `nine_days_forecast.feature`: Defines the test scenario for 9-day forecast functionality

### `/tests/`
Contains the actual test implementations:
- `test_nine_days_forecast_api.py`: Tests the HKO weather API endpoints
- `test_nine_days_forecast_ui.py`: UI automation tests using Appium and pytest-bdd

### `/utils/`
Contains helper modules:
- `driverr_actions.py`: Appium driver utility functions for element interaction, scrolling, and visibility checks
- `utils.py`: General utility functions for date calculations and data processing

### `/record_videos/`
Stores test execution recordings:
- `App_Screen_recording.webm`: Screen recording of automated test execution

## Prerequisites

### Required Software

1. **Python 3.7+**
   ```bash
   # Check Python version
   python3 --version
   ```

2. **Android SDK and Tools**
   - Android Studio (recommended)
   - Android SDK Platform Tools
   - Android SDK Build Tools

3. **Appium Server**
   ```bash
   # Install Appium globally
   npm install -g appium
   
   # Install UiAutomator2 driver
   appium driver install uiautomator2
   ```

4. **Android Emulator or Physical Device**
   - Android device/emulator with API level 21+
   - USB Debugging enabled (for physical devices)

### Python Dependencies

Install the required Python packages:

```bash
pip install pytest
pip install appium-python-client
pip install pytest-bdd
pip install requests
pip install selenium
```

Or create a `requirements.txt` file with the following content:

```
pytest>=7.0.0
appium-python-client>=2.0.0
pytest-bdd>=6.0.0
requests>=2.28.0
selenium>=4.0.0
```

## Setup Instructions

### 1. Environment Setup

1. **Install Android Studio and SDK**
   - Download and install Android Studio
   - Install Android SDK through Android Studio
   - Set up environment variables:
     ```bash
     export ANDROID_HOME=/path/to/android/sdk
     export PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/platform-tools
     ```

2. **Set up Android Emulator**
   ```bash
   # List available emulators
   emulator -list-avds
   
   # Start an emulator (replace 'emulator_name' with actual name)
   emulator -avd emulator_name
   ```

3. **Install Appium**
   ```bash
   # Install Appium server
   npm install -g appium
   
   # Install UiAutomator2 driver
   appium driver install uiautomator2
   ```

### 2. Project Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd MyObservatory_Automation
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify APK file**
   - Ensure `apk/myobservatory-5-16.apk` exists in the project directory

## Running Tests

### Prerequisites for Test Execution

1. **Start Appium Server**
   ```bash
   # Start Appium server (default port 4723)
   appium
   
   # Or start on custom port
   appium -p 4724
   ```

2. **Start Android Emulator/Device**
   ```bash
   # For emulator
   emulator -avd <emulator_name>
   
   # For physical device, ensure USB debugging is enabled
   adb devices  # Should show your device
   ```

### Running Test Suites

1. **Run All Tests**
   ```bash
   pytest
   ```

2. **Run Specific Test Files**
   ```bash
   # Run API tests only
   pytest tests/test_nine_days_forecast_api.py
   
   # Run UI tests only
   pytest tests/test_nine_days_forecast_ui.py
   ```

3. **Run with Verbose Output**
   ```bash
   pytest -v
   ```

4. **Run with Coverage Report**
   ```bash
   pytest --cov=.
   ```

### Test Configuration

The test configuration is defined in `conftest.py`:
- **Appium Server**: `http://localhost:4723/wd/hub`
- **Device Name**: `emulator-5554` (modify for your device)
- **App Package**: `hko.MyObservatory_v1_0`
- **App Activity**: `.AgreementPage`

## Test Scenarios

### API Tests (`test_nine_days_forecast_api.py`)
- Tests the HKO weather API endpoint: `https://pda.weather.gov.hk/locspc/data/fnd_e.xml`
- Validates API response structure and data format
- Checks humidity data for the day after tomorrow

### UI Tests (`test_nine_days_forecast_ui.py`)
- Automated UI testing using Appium
- Tests the 9-day forecast feature in the MyObservatory app
- Validates:
  - Navigation to forecast page
  - Display of 9-day forecast data
  - Data format validation (temperature, humidity, wind, etc.)
  - Date range verification

## Troubleshooting

### Common Issues

1. **Appium Connection Issues**
   - Ensure Appium server is running on port 4723
   - Check device/emulator is connected: `adb devices`
   - Verify device name in `conftest.py`

2. **APK Installation Issues**
   - Ensure APK file exists in `apk/` directory
   - Check APK is not corrupted
   - Verify device has sufficient storage

3. **Element Not Found Errors**
   - App UI may have changed
   - Check element locators in test files
   - Use Appium Inspector to verify element properties

4. **Permission Issues**
   - Ensure app has necessary permissions
   - Check `autoGrantPermissions` is set to `True` in capabilities

### Debug Mode

Run tests with debug output:
```bash
pytest -s -v --tb=short
```

## License

This project is for educational and testing purposes. Please ensure compliance with HKO's terms of service when using their API and application.
